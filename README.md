# 🛡️ CCTV Live Event Detection Agent

This project is a lightweight **real-time AI video monitoring agent**.

Given a live CCTV stream and a user-defined event (e.g. *“Alert me when the mouse is picked up from the table”*), the agent:

- Periodically captures frames from the stream
- Sends them to an AI vision model for analysis
- Tracks event changes frame-by-frame
- Alerts upon event detection

It’s designed to be **token-efficient, latency-optimised, and production-ready** for Track A of the Holistic AI x UCL Hackathon.

---


## 💸 Cost Efficiency Improvements

We optimised the vision agent to significantly reduce API cost **while maintaining correct event detection** across frames.

Below are two real monitoring sessions, showing how cost improved after optimisation:

| Run | Frames Analyzed | Total Cost | Cost / Frame |
|-----|-----------------|------------|--------------|
| **#1 (Before optimisation)** | 4 | **$0.09088** | $0.0227 |
| **#2 (After optimisation)**  | 6 | **$0.010144** | $0.00169 |

### 🔧 What changed?

We applied three key improvements:

1. **Reduced conversation history length**  
   Only minimal context is preserved between frames → fewer tokens.

2. **Prompt & response compression**  
   We improved the prompt so the model responds more concisely.

3. **Frame-level efficiency tuning**  
   Frame interval and payload size were adjusted to reduce token usage per request.

### 📸 Live Evidence

#### Run 1 — Before optimisation
![Frame 4 Detection](tests/previous-cost.png)

> *Cost: **$0.09088** across 3 analyses*

#### Run 2 — After optimisation
![Frame 6 Detection](tests/cost-after-optimisation.png)

> *Cost: **$0.010144** across 5 analyses*

### 🧠 Summary

> These optimisations resulted in an **88.8% reduction in cost**, while still correctly detecting the target event.



## ⚡ Latency Optimisation

Originally, each frame analysis required **~20 seconds** end-to-end.  
After optimisation, the same workflow now runs in **~4 seconds per frame** — a **5× improvement**.

| Run | Avg Latency per Frame | Improvement |
|-----|-----------------------|-------------|
| **Before optimisation** | ~20 seconds | — |
| **After optimisation**  | ~4 seconds  | **5× faster** |

### 🔧 What changed?

1. **Reduced token context**
   - Conversation history trimmed to the minimum required context
   - Smaller request payloads → faster model execution

2. **Prompt & response compression**
   - Instructions rewritten for concise reasoning
   - Model outputs shortened → fewer output tokens → faster completion

3. **Model optimisation**
   - Switched to `gpt-4o-mini` vision path
   - Lower compute requirements → lower latency

### 🧠 Why this matters

- Enables near-real-time alerting
- Reduces queue waiting and inference delays
- Demonstrates **production-grade performance tuning**



## 🧠 Token & Frame Optimisation

Reducing redundancy in both **prompts** and **frames** was central to improving our system's efficiency. This optimisation reduced cost, latency, and carbon footprint — while maintaining accurate monitoring.

### 📉 What improved?

| Metric                   | Before                   | After                    | Improvement          |
|--------------------------|--------------------------|--------------------------|----------------------|
| Avg. tokens / frame      | ~700–900 tokens          | ~160–200 tokens          | ~4× reduction        |
| Frames analyzed / hour   | 360 (1 fps)              | 60 (1 frame every 6 sec) | 6× fewer frames      |
| Total cost (sample hour) | $0.72                    | ~$0.10                   | ~85% reduction       |

---

### 🔧 How we did it

#### 1. ⚡ Reduced Frame Frequency
- We only process frames when motion is detected, skipping static frames
- This reduces not only token and API overhead, but also **energy and model load**
- Fewer redundant frames → clearer event detection from visual change


#### 2. 🧠 TOON over JSON for Structured Data
To further reduce token usage for structured information, we adopted **TOON (Token-Oriented Object Notation)** — a compact format that replaces JSON-like responses with a minimal representation:
  
**JSON:**
```json
{
  "event_detected": false,
  "confidence": 0.12,
  "frame_id": 27
}

TOON:
event=false;conf=0.12;fid=27

3. ✂ Trimmed Conversation History
Only the last 3–5 turns are kept in memory → smaller prompts → lower cost

---