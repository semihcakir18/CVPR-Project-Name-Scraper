from bs4 import BeautifulSoup
import os

def extract_paper_titles(file_path):
    # Check if the file exists
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        return []

    # Read the HTML file
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    # Parse with BeautifulSoup
    soup = BeautifulSoup(html_content, "html.parser")

    # Find all table rows (tr)
    rows = soup.find_all("tr")

    titles = []

    for row in rows:
        # Get cells (td) in the current row
        cells = row.find_all("td")
        
        # Skip if no cells are found (e.g., header rows with th)
        if not cells:
            continue

        # The paper title is usually in the first cell
        first_cell = cells[0]

        # The title might be inside an <a> tag (if linked)
        link_title = first_cell.find("a")
        
        # Or inside a <strong> tag (if not linked)
        bold_title = first_cell.find("strong")

        title_text = ""

        if link_title:
            title_text = link_title.get_text(strip=True)
        elif bold_title:
            title_text = bold_title.get_text(strip=True)
        
        # If a valid title is found, add it to the list
        # (Checks to ensure we aren't adding empty strings)
        if title_text:
            titles.append(title_text)

    return titles

# --- Usage ---
# Make sure the file name matches your HTML file exactly
html_filename = "CVPR 2025 Accepted Papers.html" 

extracted_titles = extract_paper_titles(html_filename)

if extracted_titles:
    print(f"Total {len(extracted_titles)} papers found:\n")
    for i, title in enumerate(extracted_titles, 1):
        print(f"{i}. {title}")
        
    # Optionally, save results to a text file
    output_filename = "paper_list.txt"
    with open(output_filename, "w", encoding="utf-8") as f_out:
        for title in extracted_titles:
            f_out.write(title + "\n")
    print(f"\nPaper titles have been saved to '{output_filename}'.")