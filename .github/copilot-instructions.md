# Poker Bot Assistant - AI Coding Instructions

## Overview
This is a **vision-based poker bot** that uses OpenCV to identify cards on screen and provides strategic advice. The bot operates in four distinct phases: anchor setup, card recognition, strategy calculation, and UI overlay display.

## Architecture & Data Flow

### Core Components

1. **Geometra** (`geometra.py`) - Screen Calibration Module
   - Locates a visual anchor (logo/reference point) on screen using `pyautogui.locateOnScreen()`
   - Maps card positions relative to anchor coordinates
   - Saves coordinates as JSON in `config.json`
   - **Pattern**: All screen positions are stored as relative offsets from the anchor, enabling portability across screen resolutions

2. **Riconoscimento** (`riconoscimento.py`) - Card Recognition Engine
   - `CardIdentifier` class loads rank/suit templates from `assets/ranks/` and `assets/suits/`
   - Uses OpenCV template matching (`cv2.matchTemplate()` with `TM_CCOEFF_NORMED`) to identify cards
   - Threshold-based confidence scoring (default 0.7) for accuracy
   - **Key Pattern**: Template matching returns "?" when confidence < threshold (safety mechanism)

3. **Poker Assistant** (`poker_assist.py`) - Strategy Brain
   - Integrates `treys` library (poker hand evaluation)
   - Calculates hand strength using Treys ranking system (lower numbers = stronger hands)
   - Computes pot odds: `cost_to_call / (total_pot + cost_to_call) * 100`
   - Compares equity vs pot odds to recommend: ALL-IN → RAISE → CALL → FOLD
   - **Key Pattern**: Equity > Pot Odds = profitable play

4. **Main Bot** (`main.py`) - Orchestration
   - Loads config.json (screen coordinates)
   - Captures full-screen screenshots in game loop
   - Extracts card regions using config coordinates
   - Feeds cropped images to `CardIdentifier`
   - Passes identified cards to strategy engine

5. **Overlay** (`overlay.py`) - UI Display
   - Creates persistent tkinter overlay window (`-topmost` attribute)
   - Auto-dismisses after 3 seconds
   - Color-coded recommendations (green=CALL, red=FOLD)

## Development Workflows

### Setup & Initialization
```powershell
# Initialize venv (first time only)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
python -m pip install -r requirements.txt
```

### Anchor & Card Template Setup (One-Time)
1. **Create anchor image**: `python crea_ancora.py` (timer-based) or `python crea_manuale.py` (manual ROI selection)
   - Saves `assets/anchor.png` (60×60 px reference point)
2. **Map card positions**: `python geometra.py`
   - Interactive prompts to click card areas
   - Generates `config.json` with relative coordinates
3. **Add card templates**: Place `.png` files in `assets/ranks/` (K.png, Q.png, etc.) and `assets/suits/` (hearts.png, diamonds.png, etc.)

### Running the Bot
```powershell
# Via helper script (recommended, activates venv automatically)
.\run.ps1

# Or directly
python main.py
```

## Project-Specific Conventions & Patterns

### 1. **Relative Coordinate System**
- All screen positions stored relative to anchor point to avoid hardcoded pixel values
- Config structure: `{"carta_sx": [x, y, w, h], "carta_dx": [x, y, w, h], ...}`
- Anchor found via template matching; cards positioned as offsets from anchor

### 2. **Template Matching with Safety**
- OpenCV `matchTemplate()` uses `TM_CCOEFF_NORMED` (normalized correlation, 0-1 range)
- Confidence threshold = 0.7 (configurable in `identifica_carta()`)
- Returns "?" instead of guessing if confidence falls below threshold
- Template must be smaller than the cropped card region

### 3. **Card Representation**
- Identified as `rank_suit` tuples: ("K", "♥") or ("A", "♠")
- **Treys library format**: `Card.new('Kh')` (uppercase, suit as single letter: h/d/c/s)
- Conversion needed when passing from OpenCV ID to Treys evaluator

### 4. **Decision Logic**
- Equity calculation: `(7462 - treys_score) / 7462 * 100` (Treys uses 1-7462 hand strength scale)
- **Critical**: Equity > Pot Odds triggers profitable action; always compare after accounting for position/game state
- Margin-based recommendations: >20% advantage = ALL-IN, 5-20% = RAISE, <5% = CALL MARGINAL

### 5. **Grayscale Processing**
- Card images converted to grayscale early in pipeline for consistency
- `cv2.imread(path, 0)` loads templates directly as grayscale
- Improves matching reliability across lighting conditions

## External Dependencies & Integration

- **treys** (`poker_assist.py`): Hand evaluation library; provides `Evaluator.evaluate()` and hand ranking
- **OpenCV** (`cv2`): Template matching; screen region extraction; image conversion
- **PyAutoGUI** (`pyautogui`): Screenshot capture; anchor location on screen; mouse position detection
- **JSON** (`config.json`): Persists screen calibration across sessions

## Common Task Patterns

### Adding New Card Position Tracking
1. Run `geometra.py` interactively; enter new area name (e.g., "flop1")
2. Click the two corners; coordinates auto-saved to config
3. Update `main.py` to extract and process that region: `config['flop1']`

### Improving Card Recognition Accuracy
1. Add high-contrast template images to `assets/ranks/` and `assets/suits/`
2. Adjust threshold in `identifica_carta(soglia=X)` if getting false positives/negatives
3. Test with `python test_ancora.py` (minimal test harness)

### Debugging Screen Coordinate Issues
- Verify anchor is on screen before running bot
- Check `config.json` coordinates are within screen bounds: `x + w < screen_width`, `y + h < screen_height`
- Use `cv2.imshow()` in main loop to visualize detected regions
- If anchor not found, run `crea_ancora.py` or `crea_manuale.py` again

## Testing & Validation

- **`test_ancora.py`**: Minimal harness for anchor location testing
- Manual testing: visually inspect `cv2.imshow()` frames in main loop
- No automated unit tests; rely on interactive validation
- Treys library pre-tested (external dependency)

## File Organization Notes

- **`old/`**: Deprecated prototype strategies (ignore for new development)
- **`scripts/`**: Utility scripts (e.g., placeholder generation)
- **Always activate venv** before running any Python scripts; system Python lacks required packages
