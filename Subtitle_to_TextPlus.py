# Subtitle to Text+ Converter - Template Method
# Uses your pre-styled template to create Text+ objects with subtitle text and timing

# ============================================================================
# CONFIGURATION: Set this to True or False
# ============================================================================
REMOVE_PUNCTUATION = False  # Change to True to remove . and , from subtitles
# ============================================================================

project = resolve.GetProjectManager().GetCurrentProject()
timeline = project.GetCurrentTimeline()
media_pool = project.GetMediaPool()

print("=" * 70)
print("SUBTITLE TO TEXT+ CONVERTER")
print("=" * 70)
print("Configuration: REMOVE_PUNCTUATION = " + str(REMOVE_PUNCTUATION))
print("=" * 70)

# Step 1: Get template
print("\nStep 1: Looking for template...")

root_folder = media_pool.GetRootFolder()
template_clip = None

for clip in root_folder.GetClipList():
    clip_name = clip.GetClipProperty("Clip Name")
    if clip_name == "template":
        template_clip = clip
        print("Found template: " + clip_name)
        break

if template_clip is None:
    print("\nERROR: No template found!")
    print("\n" + "=" * 70)
    print("ONE-TIME SETUP:")
    print("=" * 70)
    print("1. Right-click timeline -> 'New Fusion Clip' (1 frame duration)")
    print("2. Go to Fusion page")
    print("3. Add TextPlus node (Shift+Space -> type 'TextPlus')")
    print("4. Style it exactly how you want:")
    print("   - Font family and size")
    print("   - Text color")
    print("   - Outline color and width")
    print("   - Shadow settings")
    print("   - Position (top, center, or bottom)")
    print("   - Any other styling")
    print("5. Go back to Edit page")
    print("6. Right-click the clip -> 'Add to Media Pool'")
    print("7. Rename it 'template'")
    print("8. Run this script again")
    print("=" * 70)
    exit()

# Step 2: Scan subtitles
print("\nStep 2: Scanning subtitles...")

items = timeline.GetItemListInTrack("subtitle", 1)

if not items:
    print("ERROR: No subtitle items found on track 1")
    exit()

subtitles = []

for item in items:
    try:
        start = item.GetStart()
        duration = item.GetDuration()
        text = item.GetName()
        is_enabled = item.GetClipEnabled()  # Check if subtitle is enabled or disabled
        
        if text.strip():
            subtitles.append({
                'start': start,
                'duration': duration,
                'text': text.strip(),
                'original_text': text.strip(),
                'enabled': is_enabled
            })
    except:
        continue

subtitles.sort(key=lambda x: x['start'])
print("Found " + str(len(subtitles)) + " subtitles")

# Count enabled vs disabled
enabled_count = sum(1 for s in subtitles if s['enabled'])
disabled_count = len(subtitles) - enabled_count

print("  Enabled: " + str(enabled_count))
print("  Disabled: " + str(disabled_count))

# Apply punctuation filter if enabled
if REMOVE_PUNCTUATION:
    print("\nFiltering out . and , from all subtitles...")
    
    for sub in subtitles:
        sub['text'] = sub['text'].replace('.', '').replace(',', '')
    
    print("Punctuation removed!")
    print("\nExample:")
    print("  Before: " + subtitles[0]['original_text'])
    print("  After:  " + subtitles[0]['text'])
else:
    print("\nKeeping original text with punctuation.")

# Step 3: Create Text+ clips from template
print("\nStep 3: Creating " + str(len(subtitles)) + " Text+ clips...")

video_track = timeline.GetTrackCount("video")
created = 0

for i, sub in enumerate(subtitles):
    success = media_pool.AppendToTimeline([{
        "mediaPoolItem": template_clip,
        "startFrame": 0,
        "endFrame": sub['duration'],  # Use full duration, not duration-1
        "trackIndex": video_track,
        "recordFrame": sub['start']
    }])
    
    if success:
        created += 1
        if (i + 1) % 20 == 0:
            print("  Created: " + str(i + 1) + "/" + str(len(subtitles)))

print("Created " + str(created) + " clips")

# Step 4: Set text for each clip
print("\nStep 4: Setting text and matching enabled/disabled state...")

updated = 0
disabled_applied = 0
track_items = timeline.GetItemListInTrack("video", video_track)

for sub in subtitles:
    for item in track_items:
        if item.GetStart() == sub['start']:
            try:
                comp = item.GetFusionCompByIndex(1)
                
                if comp:
                    comp.StartUndo("Set Text")
                    comp.Lock()
                    
                    all_tools = comp.GetToolList(False)
                    
                    for tool_name, tool_obj in all_tools.items():
                        if tool_name != 0:
                            try:
                                if tool_obj.ID == "TextPlus":
                                    tool_obj.SetInput("StyledText", sub['text'])
                                    updated += 1
                                    
                                    if updated % 10 == 0:
                                        print("  Updated: " + str(updated) + "/" + str(len(subtitles)))
                                    
                                    break
                            except:
                                pass
                    
                    comp.Unlock()
                    comp.EndUndo(True)
                
                # Apply enabled/disabled state to match subtitle
                if not sub['enabled']:
                    item.SetClipEnabled(False)
                    disabled_applied += 1
                    
            except:
                pass
            break

print("\n" + "=" * 70)
print("COMPLETE!")
print("=" * 70)
print("Created: " + str(created) + " Text+ clips")
print("Updated: " + str(updated) + " with text")
print("Disabled: " + str(disabled_applied) + " clips (matching subtitle state)")
print("")
print("Your Text+ objects have:")
print("- Exact text from subtitles")
print("- Same timing as subtitles")
print("- Same enabled/disabled state as subtitles")
print("- Your custom styling from template")
print("")
print("You can now delete the subtitle track if desired.")
print("=" * 70)
