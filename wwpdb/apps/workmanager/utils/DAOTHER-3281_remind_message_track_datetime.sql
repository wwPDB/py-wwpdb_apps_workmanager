-- DAOTHER-3281: Store time as well as date for message-track columns so WFM
-- sorting by Msg Recv / Msg Sent / Val Sent / Rem Sent is stable within a day.
-- Run against the status database (SITE_DB_DATABASE_NAME) before deploying the
-- LoadRemindMessageTrack change that writes '%Y-%m-%d %H:%M:%S'.

ALTER TABLE remind_message_track
  MODIFY COLUMN last_reminder_sent_date DATETIME DEFAULT NULL,
  MODIFY COLUMN last_validation_sent_date DATETIME DEFAULT NULL,
  MODIFY COLUMN last_message_sent_date DATETIME DEFAULT NULL,
  MODIFY COLUMN last_message_received_date DATETIME DEFAULT NULL;

-- After ALTER, re-run LoadRemindMessageTrack for active entries so existing
-- date-only values are refreshed with full timestamps from message files.
