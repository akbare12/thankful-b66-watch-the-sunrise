import os

# The entry text, exactly as it must appear in entry.txt.
TEXT = "Thank you — all night you read under the dark, and morning slipped past without you ever seeing it. So come with me to the small hill before first light. We sit and say nothing. The sky turns rose, then gold, and the sun lifts over the field. Keep that morning. Its colours will stay behind your eyes long after the sun is up."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
# Write the text byte-for-byte; no trailing newline is added.
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
