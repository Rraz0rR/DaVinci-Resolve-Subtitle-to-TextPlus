# DaVinci Resolve: Subtitle to Text+ Converter

Convert subtitle tracks to Text+ objects in DaVinci Resolve while preserving timing, styling, and enabled/disabled states.

## Features

✅ **Template-Based Styling** - Style one Text+ object, use it for all subtitles  
✅ **Perfect Timing** - Preserves exact subtitle timing with no gaps  
✅ **Enabled/Disabled State** - Matches subtitle enabled/disabled states  
✅ **Punctuation Filter** - Optional removal of periods and commas  
✅ **Works with Any Number of Subtitles** - Automatically processes all subtitles on track 1  
✅ **Progress Tracking** - Real-time progress updates during conversion  

## Why Use This?

DaVinci Resolve's subtitle track has limitations:
- Limited styling options
- Can't apply Fusion effects
- Can't animate individual words
- Difficult to apply color grading

Converting to Text+ objects gives you:
- Full Fusion page access
- Advanced animations
- Complete styling control
- Individual clip manipulation

## Requirements

- **DaVinci Resolve Studio** (tested on version 18+)
- Python scripting enabled
- Subtitle track on track 1
- Pre-styled template clip

## Installation

### Method 1: Scripts Menu (Recommended)

1. Download `Subtitle_to_TextPlus.py`
2. Place it in your DaVinci Resolve scripts folder:
   - **Windows**: `%APPDATA%\Blackmagic Design\DaVinci Resolve\Support\Fusion\Scripts\Comp\`
   - **Mac**: `~/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion/Scripts/Comp/`
   - **Linux**: `~/.local/share/DaVinciResolve/Fusion/Scripts/Comp/`
3. Restart DaVinci Resolve
4. Access via **Workspace → Scripts → Comp → Subtitle_to_TextPlus**

### Method 2: Console (Quick Test)

1. Download `Subtitle_to_TextPlus.py`
2. Open DaVinci Resolve Console (**Workspace → Console**)
3. Switch to **Py3** tab
4. Copy and paste the script
5. Press Enter to run

## Setup (One-Time)

Before running the script, create a styled template:

1. **Right-click on timeline** → Select **"New Fusion Clip"** (1 frame duration)
2. Go to **Fusion page** (bottom tabs)
3. Add a **TextPlus** node (Shift+Space → type "TextPlus")
4. **Style it exactly how you want:**
   - Font family and size
   - Text color
   - Outline color and width
   - Shadow settings
   - Position (top, center, or bottom)
   - Any other styling
5. Go back to **Edit page**
6. **Right-click the clip** on timeline → Select **"Add to Media Pool"**
7. In Media Pool, **rename it to "template"** (lowercase, exactly)

**Your template is now ready to use for all future conversions!**

## Usage

### Configuration

At the top of the script, set your preferences:

```python
REMOVE_PUNCTUATION = False  # Set to True to remove . and , from subtitles
```

- `True` - Removes all periods (`.`) and commas (`,`) from subtitle text
- `False` - Keeps original text with punctuation

### Running the Script

1. Open a timeline with subtitles on **subtitle track 1**
2. Ensure your **"template"** clip is in the Media Pool
3. Run the script via:
   - **Workspace → Scripts → Comp → Subtitle_to_TextPlus**, or
   - Console (Py3 tab)
4. Watch the progress in the Console output
5. Text+ objects appear on the highest video track

### Output

The script will:
- Scan all subtitles on track 1
- Create Text+ clips with your template styling
- Set the correct text for each clip
- Match the timing exactly (no gaps)
- Apply enabled/disabled states
- Report progress and completion

**Example Output:**
```
======================================================================
SUBTITLE TO TEXT+ CONVERTER
======================================================================
Configuration: REMOVE_PUNCTUATION = True
======================================================================

Step 1: Looking for template...
Found template: template

Step 2: Scanning subtitles...
Found 60 subtitles
  Enabled: 55
  Disabled: 5

Filtering out . and , from all subtitles...
Punctuation removed!

Example:
  Before: Last month.
  After:  Last month

Step 3: Creating 60 Text+ clips...
  Created: 20/60
  Created: 40/60
  Created: 60/60
Created 60 clips

Step 4: Setting text and matching enabled/disabled state...
  Updated: 10/60
  Updated: 20/60
  ...
  Updated: 60/60

======================================================================
COMPLETE!
======================================================================
Created: 60 Text+ clips
Updated: 60 with text
Disabled: 5 clips (matching subtitle state)

Your Text+ objects have:
- Exact text from subtitles
- Same timing as subtitles
- Same enabled/disabled state as subtitles
- Your custom styling from template

You can now delete the subtitle track if desired.
======================================================================
```

## Troubleshooting

### "ERROR: No template found!"

**Solution:** Create a template clip and name it exactly **"template"** (lowercase) in Media Pool.

### "ERROR: No subtitle items found on track 1"

**Solution:** Ensure your subtitles are on subtitle track 1, not a video track.

### Gaps between Text+ clips

**Solution:** Update the script to use `"endFrame": sub['duration']` instead of `sub['duration'] - 1`.

### Text not updating

**Solution:** The script uses a two-phase approach to avoid Fusion composition timing issues. Wait for "Step 4" to complete.

### Styling doesn't match template

**Solution:** The template styling is applied to all clips. Make sure your template is styled correctly before running the script.

## How It Works

1. **Template Loading** - Finds the "template" clip in Media Pool
2. **Subtitle Scanning** - Reads all subtitle items from track 1
3. **Clip Creation** - Uses `AppendToTimeline` to clone the template for each subtitle
4. **Text Setting** - Accesses each Fusion composition and sets the TextPlus node's text
5. **State Matching** - Applies enabled/disabled state to match original subtitles

## Technical Details

- Uses DaVinci Resolve Python API
- Accesses Fusion compositions via `GetFusionCompByIndex()`
- Sets text via `tool_obj.SetInput("StyledText", text)`
- Handles timing with frame-accurate positioning
- Supports disabled subtitle items

## Limitations

- Only processes **subtitle track 1**
- Subtitle styling properties (font, color, outline) are **not accessible via API**
  - This is why a template is required
- Caption position coordinates are **not accessible via API**
  - Template position is used for all clips
- Requires **DaVinci Resolve Studio** (free version has limited API)

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

MIT License - Free to use and modify

## Credits

Developed with assistance from GitHub Copilot

## Support

For issues, questions, or feature requests, please open an issue on GitHub.

---

**Note:** This script was created to work around DaVinci Resolve's subtitle track limitations and provide full creative control through Text+ objects and Fusion.
