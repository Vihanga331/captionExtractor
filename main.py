import re
from fastmcp import FastMCP
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.formatters import TextFormatter

def get_video_id(url_or_id: str) -> str:
    match = re.search(r"(?:v=|\/|youtu\.be\/)([0-9A-Za-z_-]{11})", url_or_id)
    return match.group(1) if match else url_or_id.strip()

mcp = FastMCP("extract_captions", instructions="Extract captions from YouTube videos.")

@mcp.tool
def extract_captions(url_or_id: str) -> str:
    """Enter a YouTube video URL or ID to fetch its captions (prefers Sinhala, then English)."""
    video_id = get_video_id(url_or_id)
    ytt_api = YouTubeTranscriptApi()

    try:
        transcript = ytt_api.fetch(video_id, languages=["si", "en"])
    except Exception as exc:
        return f"Could not find captions for {video_id}: {exc}"

    return TextFormatter().format_transcript(transcript)

if __name__ == "__main__":
    # For local STDIO: mcp.run()
    # For HTTP hosting: mcp.run(transport="http", host="0.0.0.0", port=8000)
    mcp.run()