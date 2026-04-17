# Prompt 05c — Product Concept Video (AI Image-to-Video)

**When:** After hero image is generated (minute 95-105, parallel with polish)
**Time budget:** 10 minutes (prompt + generation + download)
**Input:** Hero image from `out/visuals/hero.jpg` or `out/visuals/mockup.jpg`
**Output:** 5-10 second MP4 saved to `out/visuals/`

---

## Why Video

A short animated product concept video on the title or solution slide is an instant differentiator. Most teams submit static decks. Even 5 seconds of motion signals "this team is operating at a different level." It's not about the video itself — it's about the signal.

---

## Recommended Tool: Runway Gen-3 Alpha Turbo

**URL:** https://app.runwayml.com
**Why:** Best image-to-video quality, fast turbo mode (~30 sec generation), simple UI.
**Cost:** Free tier gives ~40 sec of video. Paid plans start at $15/mo.

**Backup options:**
- Kling 1.6 (https://klingai.com) — longer clips, free tier available
- Google Veo 2 (via AI Studio) — high quality, slower
- Minimax/Hailuo (https://hailuoai.video) — free, surprisingly good

**Pre-competition:** Sign up and test at least one generation BEFORE competition day. Don't discover login issues at 10:45 AM.

---

## Which Image to Animate

| Source | Motion Style | Best For |
|--------|-------------|----------|
| Hero image (`hero.jpg`) | Slow zoom, subtle parallax, atmosphere | Title slide — sets mood |
| App mockup (`mockup.jpg`) | UI elements animate, screen scrolls | Solution slide — product feels real |

**Default:** Animate the hero image. It's lower risk (abstract motion looks good) and higher impact (title slide is first impression).

---

## Motion Prompt Templates

### Hero Image — Atmospheric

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

## Competition Day Flow

```
Claude: "Here's your video prompt. Upload hero.jpg to Runway and use this motion prompt."
  ↓
Scott: Opens Runway, uploads image, pastes motion prompt, hits Generate (~30 sec)
  ↓
Scott: Downloads MP4 to out/visuals/hero_video.mp4
  ↓
Claude: Provides PowerPoint embed instructions
  ↓
Scott: Inserts video on title slide (or solution slide)
  ↓
  Total time: ~5-8 minutes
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

# Full-bleed video background
slide.shapes.add_movie(
    "out/visuals/hero_video.mp4",
    left=0, top=0,
    width=prs.slide_width,
    height=prs.slide_height,
    poster_frame_image="out/visuals/hero.jpg",  # Static fallback
    mime_type="video/mp4"
)

# Move video behind text
shape = slide.shapes[-1]
slide.shapes._spTree.remove(shape._element)
slide.shapes._spTree.insert(2, shape._element)

prs.save("out/deck.pptx")
```

**Note:** `poster_frame_image` is the static frame shown before playback — use the original hero image so the slide looks good even if video doesn't auto-play.

---

## Playback Gotchas

- **Projector/external display:** Test playback on the actual presentation setup if possible. Some projectors lag on video.
- **Auto-play:** Set video to start automatically. Don't rely on clicking.
- **Loop:** For background videos, loop. For product demos, play once.
- **File size:** Keep under 20MB. 5-second clips at 1080p are typically 3-8MB.
- **Fallback:** Always keep the static hero image on the slide BEHIND the video. If video fails, the slide still looks professional.
- **Google Slides:** If submitting via Google Slides, video embed works differently — Insert → Video → Upload. Test this in advance.

---

## Quality Checklist

- [ ] Video is 5-10 seconds (not longer — it's an accent, not a feature film)
- [ ] Motion is smooth and subtle (no jarring camera moves or distortion)
- [ ] Colors match the deck palette
- [ ] No AI artifacts (warped faces, melting objects, extra fingers)
- [ ] Fallback static image is in place behind the video
- [ ] Auto-play is set
- [ ] File saved to `out/visuals/hero_video.mp4`

---

## Skip Conditions

Skip video generation if:
- **Time is tight** (< 15 min remaining) — static image is fine
- **Image generation failed** — no source image to animate
- **Runway/tool is down** — don't waste time troubleshooting
- **The hero image has people with visible faces** — image-to-video often distorts faces

The video is a bonus differentiator, not a requirement. A polished static deck beats a deck with a janky video every time.
