# SnapGuide 📸

**SnapGuide helps you take better photos at any event.**

Pick an occasion and I will show you:
- 5 shot ideas to capture
- a simple pose tip for each shot
- a surprise idea to try

## Occasions
Wedding, Birthday Party, Friends Meetup, Travel, Graduation, Family gathering, and Portrait.

## Run it locally

1. Install Python.
2. Open the project folder in your terminal.
3. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Start SnapGuide:

   ```bash
   streamlit run snapguide.py
   ```

The app opens in your browser. Select an occasion and click **Show me my shot ideas**.
Use **Yes — let's capture another moment!** to try another occasion, or **No — I'm done for now** to end the experience.


## Files
- `snapguide.py` — Streamlit app
- `SnapGuide.ipynb` — notebook version
- `requirements.txt` — dependencies
- `README.md` — project instructions


## How the loop works in Streamlit
Streamlit reruns the script after a user interacts with a button, rather than waiting inside a terminal `while` loop. SnapGuide uses `st.session_state` to preserve its active/finished state between reruns, so the repeat-or-exit flow behaves like your original loop.
