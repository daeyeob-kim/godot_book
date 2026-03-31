import os
import re

def generate_summary():
    with open('목차.md', 'r', encoding='utf-8') as f:
        lines = f.readlines()

    summary = ["# Summary\n"]
    
    current_part = None
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Part
        part_match = re.search(r'## (Part \d+:.+)', line)
        if part_match:
            summary.append(f"\n### {part_match.group(1)}\n")
            continue
            
        # Chapter
        chapter_match = re.search(r'### Chapter (\d+)\. (.+)', line)
        if chapter_match:
            ch_num = chapter_match.group(1).zfill(2)
            title = chapter_match.group(2)
            intro_file = f"ch{ch_num}/ch{ch_num}_intro.md"
            if os.path.exists(intro_file):
                summary.append(f"- [Chapter {int(ch_num)}. {title}]({intro_file})\n")
            else:
                summary.append(f"- Chapter {int(ch_num)}. {title}\n")
            continue
            
        # Section
        section_match = re.search(r'- (\d+)\.(\d+) (.+)', line)
        if section_match:
            ch_num = section_match.group(1).zfill(2)
            sec_num = section_match.group(2).zfill(2)
            title = section_match.group(3)
            sec_file = f"ch{ch_num}/ch{ch_num}_{sec_num}.md"
            if os.path.exists(sec_file):
                summary.append(f"  - [{section_match.group(1)}.{section_match.group(2)} {title}]({sec_file})\n")
            continue

        # Appendix
        appendix_match = re.search(r'### 부록 ([A-Z])\. (.+)', line)
        if appendix_match:
            app_id = appendix_match.group(1)
            title = appendix_match.group(2)
            # Link to the anchor if we want, but for now just link to the file if it exists
            app_file = "appendix/appendix_full.md"
            if os.path.exists(app_file):
                summary.append(f"- [부록 {app_id}. {title}]({app_file})\n")
            continue

    with open('SUMMARY.md', 'w', encoding='utf-8') as f:
        f.writelines(summary)

if __name__ == "__main__":
    generate_summary()
