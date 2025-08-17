#!/usr/bin/env python3
"""
Script to fix word count and reading time inaccuracies in course data
"""

import re
import json
from data.course_data import COURSE_MODULES

def count_words(text):
    """Count words in text, excluding extra whitespace"""
    return len(text.split())

def calculate_reading_time(word_count, wpm=250):
    """Calculate reading time in seconds at given WPM"""
    return round((word_count / wpm) * 60)

def fix_module_data():
    """Fix word counts and reading times for all modules"""
    
    updates_made = []
    
    for module_idx, module in enumerate(COURSE_MODULES):
        module_id = module.get("id", module_idx + 1)
        
        if "content" in module and "sections" in module["content"]:
            for section_idx, section in enumerate(module["content"]["sections"]):
                section_num = section_idx + 1
                
                if "content" in section:
                    content = section["content"]
                    
                    # Calculate actual values
                    actual_word_count = count_words(content)
                    actual_reading_time = calculate_reading_time(actual_word_count)
                    
                    # Get declared values
                    declared_word_count = section.get("wordCount", 0)
                    declared_reading_time = section.get("readingTimeSeconds", 0)
                    
                    # Check if updates needed (with 5% tolerance for word count)
                    word_count_needs_update = abs(actual_word_count - declared_word_count) > actual_word_count * 0.05
                    reading_time_needs_update = abs(actual_reading_time - declared_reading_time) > 5
                    
                    if word_count_needs_update or reading_time_needs_update:
                        updates_made.append({
                            "module": module_id,
                            "section": section_num,
                            "title": section.get("title", ""),
                            "old_word_count": declared_word_count,
                            "new_word_count": actual_word_count,
                            "old_reading_time": declared_reading_time,
                            "new_reading_time": actual_reading_time
                        })
                        
                        # Update the values
                        section["wordCount"] = actual_word_count
                        section["readingTimeSeconds"] = actual_reading_time
    
    return updates_made

def calculate_total_time_compliance():
    """Calculate total course time and compliance"""
    
    total_reading_time = 0
    total_video_time = 0 
    total_chart_time = 0
    module_durations = []
    
    for module in COURSE_MODULES:
        module_reading_time = 0
        module_video_time = 0
        module_chart_time = 0
        
        # Reading time from sections
        if "content" in module and "sections" in module["content"]:
            for section in module["content"]["sections"]:
                module_reading_time += section.get("readingTimeSeconds", 0)
        
        # Video time
        if "videos" in module:
            for video in module["videos"]:
                module_video_time += video.get("duration", 0)
        
        # Chart time
        if "charts" in module:
            for chart in module["charts"]:
                module_chart_time += chart.get("minViewTime", 0)
        
        module_total = module_reading_time + module_video_time + module_chart_time
        module_durations.append({
            "id": module.get("id"),
            "title": module.get("title", ""),
            "reading_seconds": module_reading_time,
            "video_seconds": module_video_time,
            "chart_seconds": module_chart_time,
            "total_seconds": module_total,
            "total_minutes": round(module_total / 60, 1),
            "current_duration": module.get("duration", 0)
        })
        
        total_reading_time += module_reading_time
        total_video_time += module_video_time
        total_chart_time += module_chart_time
    
    total_seconds = total_reading_time + total_video_time + total_chart_time
    total_minutes = total_seconds / 60
    
    return {
        "total_reading_minutes": round(total_reading_time / 60, 1),
        "total_video_minutes": round(total_video_time / 60, 1),
        "total_chart_minutes": round(total_chart_time / 60, 1),
        "total_content_minutes": round(total_minutes, 1),
        "required_minutes": 320,
        "shortfall_minutes": round(320 - total_minutes, 1),
        "module_details": module_durations
    }

def suggest_duration_adjustments():
    """Suggest how to adjust module durations to meet 320-minute requirement"""
    
    time_analysis = calculate_total_time_compliance()
    shortfall = time_analysis["shortfall_minutes"]
    
    if shortfall <= 0:
        return "Course already meets time requirements!"
    
    # Distribute additional time across modules
    additional_time_per_module = shortfall / 8
    
    suggestions = []
    suggestions.append(f"Need to add {shortfall} minutes total to meet 320-minute requirement")
    suggestions.append(f"Suggested approach: Add ~{additional_time_per_module:.1f} minutes per module")
    suggestions.append("\nOptions to increase time:")
    suggestions.append("1. Add reflection/discussion time to each module")
    suggestions.append("2. Include interactive exercises or activities")
    suggestions.append("3. Add more detailed video content")
    suggestions.append("4. Include practice quizzes with explanations")
    suggestions.append("5. Add case study analysis time")
    
    return "\n".join(suggestions)

if __name__ == "__main__":
    print("Fixing Course Data...")
    print("=" * 50)
    
    # Fix word counts and reading times
    updates = fix_module_data()
    
    if updates:
        print(f"Made {len(updates)} updates:")
        for update in updates:
            print(f"  Module {update['module']}, Section {update['section']}: {update['title']}")
            print(f"    Word count: {update['old_word_count']} → {update['new_word_count']}")
            print(f"    Reading time: {update['old_reading_time']}s → {update['new_reading_time']}s")
    else:
        print("No word count/reading time updates needed.")
    
    print("\n" + "=" * 50)
    print("Time Compliance Analysis:")
    print("=" * 50)
    
    time_analysis = calculate_total_time_compliance()
    print(f"Content time breakdown:")
    print(f"  Reading: {time_analysis['total_reading_minutes']} minutes")
    print(f"  Videos: {time_analysis['total_video_minutes']} minutes") 
    print(f"  Charts: {time_analysis['total_chart_minutes']} minutes")
    print(f"  Total content: {time_analysis['total_content_minutes']} minutes")
    print(f"  Required: {time_analysis['required_minutes']} minutes")
    print(f"  Shortfall: {time_analysis['shortfall_minutes']} minutes")
    
    print("\n" + "=" * 30)
    print("Per-Module Breakdown:")
    print("=" * 30)
    for module in time_analysis['module_details']:
        print(f"Module {module['id']}: {module['title']}")
        print(f"  Current duration: {module['current_duration']} min")
        print(f"  Content time: {module['total_minutes']} min")
        print(f"  (Reading: {module['reading_seconds']/60:.1f}, Video: {module['video_seconds']/60:.1f}, Charts: {module['chart_seconds']/60:.1f})")
    
    print("\n" + "=" * 50)
    print("Duration Adjustment Suggestions:")
    print("=" * 50)
    print(suggest_duration_adjustments())