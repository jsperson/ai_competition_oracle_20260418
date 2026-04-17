# Prompt 05c — Product Concept Video (AI Image-to-Video)

**When:** Only after the deck is fully polished and submission-ready. This is end-of-run bonus polish, NOT a mid-pipeline step.
**Time budget:** 10-15 minutes (generation + download + embed)
**Input:** Hero image from `out/visuals/hero.jpg` or `out/visuals/mockup.jpg`
**Output:** 5-8 second MP4 saved to `out/visuals/`

---

## Gate — Do Not Start Unless All True

1. [ ] The deck is complete — every slide polished, numbers verified, one-pager done, dashboard done
2. [ ] At least **30 minutes** remain before submission (video generation takes 1-3 min, plus re-rolls, plus embed)
3. [ ] Gemini API budget has **$5+ remaining** (a single Veo 3 clip costs ~$4; Veo 3 Fast ~$2)
4. [ ] A working hero image already exists to animate
5. [ ] The hero image does NOT have humans with visible faces (image-to-video distorts faces)

If any box is unchecked: **skip video**. A polished static deck beats a deck with a janky or rushed video every time.

---

## Why Video

Most teams submit static decks. Even 5 seconds of motion on the title slide signals "this team is operating differently." It's not about the video — it's about the signal. But the signal only helps if the rest of the deck is already strong. Do not trade deck polish for video.

---

## Recommended Path: Veo via Gemini API

Scott's `GEMINI_API_KEY` has access to Veo 2, Veo 3, and Veo 3 Fast. This is the fastest path — no new login, no new tool to learn, programmatic generation.

**Cost reality (as of 2026-04):**
| Model | Cost | Default length | Per-clip cost |
|---|---|---|---|
| `veo-2.0-generate-001` | ~$0.35/sec | 5-8 sec | $2-3 |
| `veo-3.0-fast-generate-001` | ~$0.25/sec | 8 sec | ~$2 |
| `veo-3.0-generate-001` | ~$0.50/sec | 8 sec | ~$4 |
| `veo-3.1-*-preview` | varies | varies | verify pricing first |

**Default choice:** `veo-3.0-fast-generate-001`. Fast, cheap enough for 2 attempts on a $10 budget, good quality. Only reach for `veo-3.0-generate-001` if the Fast version's output is noticeably poor.

**Generation script:**
```python
import os, time, warnings
warnings.filterwarnings('ignore')
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ['GEMINI_API_KEY'])

operation = client.models.generate_videos(
    model='veo-3.0-fast-generate-001',
    prompt='Slow cinematic zoom in. Subtle parallax between foreground and background elements. Soft ambient light shifts. Smooth, professional, no sudden movements.',
    image=types.Image(
        image_bytes=open('out/visuals/hero.jpg', 'rb').read(),
        mime_type='image/jpeg',
    ),
    config=types.GenerateVideosConfig(
        duration_seconds=8,
        aspect_ratio='16:9',
    ),
)

# Poll — Veo is async
while not operation.done:
    time.sleep(10)
    operation = client.operations.get(operation)

video = operation.response.generated_videos[0]
with open('out/visuals/hero_video.mp4', 'wb') as f:
    f.write(video.video.video_bytes)
print(f'Saved: out/visuals/hero_video.mp4 ({len(video.video.video_bytes)} bytes)')
```

Verify the Veo API shape before running — SDK signatures drift. If the above fails, print the actual `client.models.generate_videos` signature and adjust.

---

## Backup Path: Manual Tools (if API misbehaves)

Only use if the API call fails twice in a row:
- **Runway Gen-3 Alpha Turbo** — https://app.runwayml.com (free tier ~40 sec)
- **Kling 1.6** — https://klingai.com (free tier available)
- **Minimax/Hailuo** — https://hailuoai.video (free, surprisingly good)

Upload hero image, paste a motion prompt from below, generate, download to `out/visuals/hero_video.mp4`.

---

## Which Image to Animate

| Source | Motion Style | Best For |
|--------|-------------|----------|
| Hero image (`hero.jpg`) | Slow zoom, subtle parallax, atmosphere | Title slide — sets mood |
| App mockup (`mockup.jpg`) | UI elements animate, screen scrolls | Solution slide — product feels real |

**Default:** Animate the hero image. Abstract motion forgives AI artifacts; UI animation breaks when text warps.

---

## Motion Prompt Templates

### Hero Image — Atmospheric (default)
```
Slow cinematic zoom in. Subtle parallax between foreground and background elements.
Soft ambient light shifts. Gentle depth-of-field effect. Smooth, professional,
no sudden movements. 5 seconds.
```

### Hero Image — Environmental
```
Gentle environmental motion — leaves sway, light shifts, subtle shadows move.
Camera holds steady with slight drift. Calm, polished, pitch-ready. 5 seconds.
```

### App Mockup — UI Animation
```
Smooth scroll up on the phone screen. UI elements fade in sequentially.
A notification badge appears. The phone stays stationary, only screen content moves.
Clean, modern, product demo feel. 5 seconds.
```

### App Mockup — Floating Device
```
Phone slowly rotates 5 degrees left to right with subtle floating motion.
Soft shadow shifts underneath. Screen content stays visible. Premium product
showcase feel. 5 seconds.
```

---

## PowerPoint Video Embed

### Method 1: Manual Insert (fastest, recommended)

1. In PowerPoint: **Insert → Video → Movie from File**
2. Select `out/visuals/hero_video.mp4`
3. Resize to fill the slide (or position as needed)
4. Click the video → **Playback tab → Start: Automatically**
5. Set to **Loop until Stopped** if it's a background video
6. Right-click video → **Send to Back** (behind text elements)

### Method 2: python-pptx (if automating)

```python
from pptx import Presentation
from pptx.util import Inches, Emu

prs = Presentation("out/deck.pptx")
slide = prs.slides[0]  # Title slide

slide.shapes.add_movie(
    "out/visuals/hero_video.mp4",
    left=0, top=0,
    width=prs.slide_width,
    height=prs.slide_height,
    poster_frame_image="out/visuals/hero.jpg",
    mime_type="video/mp4"
)

shape = slide.shapes[-1]
slide.shapes._spTree.remove(shape._element)
slide.shapes._spTree.insert(2, shape._element)

prs.save("out/deck.pptx")
```

`poster_frame_image` is the static frame shown before playback — use the original hero image so the slide looks good even if video doesn't auto-play.

---

## Playback Gotchas

- **Auto-play:** Set video to start automatically. Don't rely on clicking.
- **Loop:** Background video → loop. Product demo → play once.
- **File size:** Keep under 20MB. 5-8 sec clips at 1080p are typically 3-8MB.
- **Fallback:** Always keep the static hero image on the slide BEHIND the video. If video fails, the slide still looks professional.
- **Google Slides:** If submitting via Google Slides, video embed works differently — Insert → Video → Upload. Test before final submission.

---

## Quality Checklist

- [ ] Video is 5-8 seconds (not longer — it's an accent)
- [ ] Motion is smooth and subtle (no jarring camera moves or distortion)
- [ ] Colors match the deck palette
- [ ] No AI artifacts (warped faces, melting objects, extra fingers)
- [ ] Fallback static image is in place behind the video
- [ ] Auto-play is set
- [ ] File saved to `out/visuals/hero_video.mp4`

---

## Hard Rules

- **One clip only** unless time and budget both allow a second. Don't generate video for multiple slides.
- **Veo 3 Fast by default.** Only upgrade to Veo 3 standard if Fast's output is visibly bad.
- **Abort if the first generation fails.** Don't burn 15 minutes debugging an SDK signature at 10:45 AM.
- **The static deck must be done first.** If any slide is still rough, fix the slide instead of adding video.
