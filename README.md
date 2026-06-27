# Paragraph Remover

A simple and intuitive tkinter GUI application to remove specific paragraphs from text files.

## Features

✨ **Easy-to-use GUI** - Clean, intuitive interface with three text panes
- **Original Text** - Paste or input your full text
- **Paragraph to Remove** - Specify the paragraph you want to delete
- **Output** - View the cleaned text

🎯 **Functionality**
- Remove specific paragraphs from text
- Automatically clean up extra blank lines
- Copy output to clipboard with one click
- Save processed text to a file
- Clear all fields to start fresh

## Installation

### Requirements
- Python 3.x
- tkinter (usually comes with Python)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/daudnisar/paragraph-remover.git
cd paragraph-remover
```

2. Run the application:
```bash
python paragraph_remover.py
```

## Usage

1. **Paste Original Text**: Paste your full text in the left "Original Text" pane
2. **Specify Paragraph**: Paste the exact paragraph you want to remove in the middle pane
3. **Remove**: Click the "Remove Paragraph" button
4. **View Output**: Your cleaned text appears in the right pane
5. **Copy or Save**: 
   - Click "Copy Output" to copy to clipboard
   - Click "Save Output" to save to a text file
   - Click "Clear All" to reset all fields

## How It Works

- The application finds and removes the exact paragraph text you specify
- Automatically removes extra blank lines that may result from deletion
- Preserves formatting of remaining text
- Supports UTF-8 encoding for all file operations

## Screenshots

The GUI features:
- Three side-by-side text editors (45 characters wide, 30 lines each)
- Four action buttons: Remove Paragraph, Copy Output, Save Output, Clear All
- Color-coded buttons for easy identification
- Warning messages for invalid inputs

## Author

Created by **Awaisnisar** on 27/06/2026

## License

MIT License - Feel free to use and modify this project

## Contributing

Contributions are welcome! Feel free to fork this repository and submit pull requests with improvements.

## Support

If you encounter any issues or have suggestions, please open an issue on the GitHub repository.

---

**Made with ❤️ using Python and tkinter**