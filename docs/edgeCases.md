Any Discord or Twitch id that goes into JSON for web/ is sent as a string.
Cause Discord IDs (an Int) go above JS's upper bound for precise Ints

Make sure to use datetime.now(UTC) or whatever timezone you settle on rather than datetime.now() just for proper awareness.