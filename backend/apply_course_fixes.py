#!/usr/bin/env python3
"""
Script to apply course data fixes by rewriting the course_data.py file
"""

import re

def count_words(text):
    """Count words in text, excluding extra whitespace"""
    return len(text.split())

def calculate_reading_time(word_count, wpm=250):
    """Calculate reading time in seconds at given WPM"""
    return round((word_count / wpm) * 60)

def fix_course_data_file():
    """Read, fix, and rewrite the course_data.py file"""
    
    with open('data/course_data.py', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Pattern to match content sections with word count and reading time
    section_pattern = r'(\{\s*"title":\s*"[^"]+",\s*"content":\s*")(.*?)(",\s*"wordCount":\s*)(\d+)(,\s*"readingTimeSeconds":\s*)(\d+)(\s*\},?)'
    
    def fix_section(match):
        title_prefix = match.group(1)
        content_text = match.group(2)
        word_count_prefix = match.group(3)
        old_word_count = match.group(4)
        reading_time_prefix = match.group(5)
        old_reading_time = match.group(6)
        suffix = match.group(7)
        
        # Calculate correct values
        actual_word_count = count_words(content_text)
        actual_reading_time = calculate_reading_time(actual_word_count)
        
        # Build fixed section
        return (
            title_prefix + 
            content_text + 
            word_count_prefix + 
            str(actual_word_count) + 
            reading_time_prefix + 
            str(actual_reading_time) +
            suffix
        )
    
    # Apply fixes
    fixed_content = re.sub(section_pattern, fix_section, content, flags=re.DOTALL)
    
    # Write back to file
    with open('data/course_data.py', 'w', encoding='utf-8') as f:
        f.write(fixed_content)
    
    print("✅ Course data file has been updated with correct word counts and reading times!")

if __name__ == "__main__":
    fix_course_data_file()