# 🛗 Elevator Control System Simulation — 11 Floors

A working simulation of a passenger elevator serving an **11-storey building**, demonstrating the **SCAN dispatch algorithm** used by real elevator controllers — call registration, directional sweep dispatch, arrival/stop decisions, load sensing against a rated capacity, and door safety interlocks.

**Author:** Asuquo, Destiny Bassey
**Registration Number:** 23/EG/CV/069
**Department:** Civil Engineering, Faculty of Engineering, University of Uyo

---

## What this project shows

| # | Mechanism | What it does |
|---|---|---|
| 1 | **Call registration** | A landing button sets a flag in a request table rather than moving the car instantly |
| 2 | **SCAN dispatch** | The car sweeps in its current direction, serving every flagged floor along the way, and only reverses once nothing is left ahead |
| 3 | **Arrival check** | At every floor passed: is it flagged, and does it match the current direction? If so, stop and open doors |
| 4 | **Load sensing** | A simulated strain gauge tracks total cabin mass; the cab is rated **680 kg (~10 passengers)** and refuses to run overloaded |
| 5 | **Door interlocks** | Doors only unlock level with the floor sill, and hold open if the load sensor or door-edge sensor trips |
| 6 | **Idle parking** | With no pending calls the car holds its last position rather than always returning to floor 1 |

**Extra features in this version:** a 7-segment digital floor readout, a live SCAN request-queue panel, a "Simulate Rush Hour" burst-call test, a door obstruction sensor test, and running stats for stops served and people carried.

## Files in this repository

| File | Purpose |
|---|---|
| `app.py` | Streamlit app — embeds the full HTML/CSS/JavaScript simulation and serves it as a live web page |
| `requirements.txt` | Python dependency needed to run `app.py` (just Streamlit) |

## Running the app

**Locally:**
```bash
pip install -r requirements.txt
streamlit run app.py
```

**Live demo (Streamlit Community Cloud):**
1. Push this repo to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) → sign in with GitHub.
3. **Create app → From existing repo**.
4. Repository: this repo. Branch: `main`. **Main file path: `app.py`**. Python version: `3.10` or `3.11`.
5. Deploy — you'll get a public link to open in class.

## Notes

Timings are compressed for demonstration purposes. This is an educational simulation and does not model jerk-limited acceleration curves or independent safety governors present in real elevator systems.

---

© Asuquo, Destiny Bassey — 23/EG/CV/069 — Department of Civil Engineering, University of Uyo
