"""
Scheduler module for Emperor Musk Bot.
Handles background evaluation and triggering of pending scheduled tweets.
"""

import logging
from datetime import datetime, timezone
import db
import joke_generator
import meme_generator
from syndication import dispatch_syndicated_post

logger = logging.getLogger(__name__)


SUPPORTED_ACCOUNTS = ["@make_elon_laugh", "@space_astronomy"]
SUPPORTED_MEDIA_THEMES = ["dark", "cyberpunk", "solar", "clean"]
SUPPORTED_COMPOSITE_LAYOUTS = ["grid", "side-by-side", "auto"]


def _normalize_composite_panels(composite_panels):
    """Normalizes composite panels into a list of {title, text} dicts; returns None when empty."""
    if composite_panels is None:
        return None
    if isinstance(composite_panels, str):
        lines = [ln.strip() for ln in composite_panels.splitlines() if ln.strip()]
        composite_panels = lines
    if not isinstance(composite_panels, list):
        raise ValueError("composite_panels must be a list of {title, text} objects or plain strings.")
    normalized = []
    for p in composite_panels:
        if isinstance(p, dict):
            title = str(p.get("title") or "Observation").strip() or "Observation"
            text = str(p.get("text") or "").strip()
            if not text:
                continue
            normalized.append({"title": title, "text": text})
        elif isinstance(p, str) and p.strip():
            item = p.strip()
            if ":" in item:
                head, _, tail = item.partition(":")
                if head.strip() and tail.strip():
                    normalized.append({"title": head.strip(), "text": tail.strip()})
                    continue
            normalized.append({"title": "Observation", "text": item})
        else:
            raise ValueError("Each composite panel must be a {title, text} object or a non-empty string.")
    if not normalized:
        return None
    if len(normalized) > 4:
        raise ValueError("A maximum of 4 composite panels is supported (grid is 2x2).")
    return normalized


def enqueue_scheduled_tweet(content, scheduled_time, persona="tactful_engineer",
                            account_handle="@make_elon_laugh", media_theme=None, db_path=db.DB_PATH,
                            composite_panels=None, composite_layout=None):
    """
    Enqueues a new tweet to be posted at scheduled_time (ISO 8601 string or YYYY-MM-DD HH:MM:SS)
    attributed to a specific account profile, optional visual meme card theme, and optional
    autonomous multi-panel composite infographic payload. When panels are supplied with
    layout 'auto' (or omitted), the optimal layout is resolved now via
    meme_generator.recommend_infographic_layout() and stored alongside the panels.
    """
    if not content or not str(content).strip():
        raise ValueError("Content cannot be empty.")

    # Validate persona
    if persona not in joke_generator.PERSONAS:
        persona = "tactful_engineer"

    # Validate and normalize account handle
    account_handle = str(account_handle).strip() if account_handle else "@make_elon_laugh"
    if not account_handle.startswith("@"):
        account_handle = f"@{account_handle}"

    # Validate media theme if provided
    clean_media = None
    if media_theme and str(media_theme).strip().lower() not in ("none", "null", ""):
        candidate_theme = str(media_theme).strip().lower()
        if candidate_theme in SUPPORTED_MEDIA_THEMES:
            clean_media = candidate_theme
        else:
            raise ValueError(f"Invalid media_theme '{media_theme}'. Choose from: {SUPPORTED_MEDIA_THEMES}")

    # Validate + normalize autonomous composite infographic payload
    clean_panels = _normalize_composite_panels(composite_panels)
    clean_layout = None
    if clean_panels:
        requested = str(composite_layout or "auto").strip().lower()
        if requested not in SUPPORTED_COMPOSITE_LAYOUTS:
            raise ValueError(
                f"Invalid composite_layout '{composite_layout}'. Choose from: {SUPPORTED_COMPOSITE_LAYOUTS}"
            )
        if requested == "auto":
            clean_layout = meme_generator.recommend_infographic_layout(panels=clean_panels)["layout"]
        else:
            clean_layout = requested

    return db.schedule_tweet(content, scheduled_time, persona=persona,
                             account_handle=account_handle, media_theme=clean_media, db_path=db_path,
                             composite_panels=clean_panels, composite_layout=clean_layout)


def get_pending_due_tweets(now_dt=None, db_path=db.DB_PATH):
    """
    Finds all pending scheduled tweets whose scheduled_time <= now_dt.
    Handles scheduled_time formatted as ISO string, datetime string, or integer unix timestamp.
    """
    if now_dt is None:
        now_dt = datetime.now(timezone.utc)

    now_str = now_dt.strftime("%Y-%m-%d %H:%M:%S")
    now_ts = now_dt.timestamp()

    pending = db.get_scheduled_tweets(status="pending", limit=50, db_path=db_path)
    due = []
    for t in pending:
        raw_st = t.get("scheduled_time")
        if isinstance(raw_st, (int, float)):
            if raw_st <= now_ts:
                due.append(t)
        elif isinstance(raw_st, str):
            # Normalize ISO-8601 'T' separator to space so datetime-local
            # values (YYYY-MM-DDTHH:MM) compare correctly against now_str.
            norm_st = raw_st.strip().replace("T", " ")
            if norm_st <= now_str:
                due.append(t)
    return due


def process_due_tweets(dry_run=True, db_path=db.DB_PATH):
    """
    Processes all due scheduled tweets. In dry-run mode, marks them sent without API calls.
    """
    due_tweets = get_pending_due_tweets(db_path=db_path)
    processed_count = 0

    for tweet in due_tweets:
        mode_label = "DRY-RUN" if dry_run else "LIVE"
        acc = tweet.get("account_handle", "@make_elon_laugh")
        media_theme = tweet.get("media_theme")
        composite_panels = tweet.get("composite_panels")
        composite_layout = tweet.get("composite_layout") or ("auto" if composite_panels else None)
        media_info = f" [Attached Meme: {media_theme}]" if media_theme else ""
        if composite_panels:
            media_info += f" [Composite Infographic: {composite_layout} x{len(composite_panels)}]"
        logger.info(
            f"[{mode_label}][Account: {acc}]{media_info} "
            f"Triggering scheduled tweet ID {tweet['id']}: {tweet['content']}"
        )

        # Generate attached meme card binary if media_theme is configured
        if media_theme:
            try:
                card_bytes = meme_generator.create_meme_card(tweet["content"], theme=media_theme)
                logger.info(
                    f"Generated {len(card_bytes)} bytes meme card card image "
                    f"({media_theme}) for tweet ID {tweet['id']}."
                )
            except Exception as meme_err:
                logger.warning(f"Failed to generate meme card for scheduled tweet {tweet['id']}: {meme_err}")

        # Render autonomous multi-panel composite infographic at dispatch
        if composite_panels:
            try:
                composite_bytes = meme_generator.create_composite_infographic(
                    panels=composite_panels,
                    title=tweet.get("content", "Cosmic Infographic Dispatch")[:80],
                    theme=media_theme or "dark",
                    layout=composite_layout or "auto",
                )
                logger.info(
                    f"Rendered {len(composite_bytes)} bytes composite infographic "
                    f"({composite_layout} x{len(composite_panels)}) for tweet ID {tweet['id']}."
                )
            except Exception as comp_err:
                logger.warning(f"Failed to render composite infographic for scheduled tweet {tweet['id']}: {comp_err}")

        # In a real environment, this sends through Tweepy or mocks it
        db.update_scheduled_tweet_status(tweet["id"], "sent", db_path=db_path)

        # Trigger syndication to federated platforms if enabled
        try:
            dispatch_syndicated_post(tweet["content"], dry_run=dry_run)
        except Exception as e:
            logger.warning(f"Federated syndication failed for scheduled tweet {tweet['id']}: {e}")

        processed_count += 1

    return processed_count


def recommend_optimal_post_slot(now_dt=None, db_path=db.DB_PATH):
    """
    Recommends an optimal post scheduling slot based on audience activity patterns
    and high-engagement space & tech industry windows (e.g., 09:00, 13:00, 17:00 UTC).
    Returns a dict with 'slot_iso', 'slot_formatted', 'hour_utc', and 'reasoning'.
    """
    if now_dt is None:
        now_dt = datetime.now(timezone.utc)

    # Candidate high-traffic UTC engagement hours for tech/space audiences
    peak_hours = [9, 13, 17, 21]

    # Find the next peak hour today, or the first peak hour tomorrow if today's have passed
    target_date = now_dt.date()
    target_hour = None

    for h in peak_hours:
        candidate_dt = datetime(
            target_date.year, target_date.month, target_date.day, h, 0, 0, tzinfo=timezone.utc
        )
        if candidate_dt > now_dt:
            target_hour = h
            break

    if target_hour is None:
        # Move to first slot of tomorrow
        from datetime import timedelta
        target_date = target_date + timedelta(days=1)
        target_hour = peak_hours[0]

    optimal_dt = datetime(
        target_date.year, target_date.month, target_date.day, target_hour, 0, 0, tzinfo=timezone.utc
    )

    reasonings = {
        9: "Morning orbital telemetry & European tech commute peak (09:00 UTC)",
        13: "US East Coast morning wake-up & European afternoon peak (13:00 UTC)",
        17: "US West Coast tech morning & US East Coast lunch engagement peak (17:00 UTC)",
        21: "US evening prime-time launch & astrophysics discussion peak (21:00 UTC)"
    }

    reasoning = reasonings.get(
        target_hour, "Optimized engagement window for space science & tech audiences."
    )

    return {
        "slot_iso": optimal_dt.strftime("%Y-%m-%dT%H:%M"),
        "slot_formatted": optimal_dt.strftime("%Y-%m-%d %H:%M:%S UTC"),
        "hour_utc": target_hour,
        "reasoning": reasoning
    }
