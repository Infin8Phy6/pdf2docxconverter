#first we are going to import the needed libraries
# The standard Python interface to the Tcl/Tk GUI toolkit
import tkinter as tk
from tkinter import filedialog, messagebox   # filedialog for opening/saving files, messagebox for showing pop-up messages
from pdf2docx import Converter # The core library for converting PDF to DOCX

# Define the conversion function
def convert_pdf_to_docx(pdf_file_path, docx_file_path):
    """
    Converts a PDF file to a DOCX file.
    
    Args:
        pdf_file_path (str): The path to the input PDF file.
        docx_file_path (str): The path for the output DOCX file.
    """
# next the try block
    try:
            # Create a Converter object with the input PDF file
            cv = Converter(pdf_file_path)
            # Perform the conversion from PDF to DOCX. start=0 and end=None converts all pages.
            cv.convert(docx_file_path, start=0, end=None)
            # Close the converter to release the file lock
            cv.close()
            # Return True upon successful conversion
            return True
    except Exception as e:
            # If an error occurs, show an error message box to the user
            messagebox.showerror("Error", f"Error converting PDF to DOCX: {e}")
            # Return False to indicate the conversion failed
            return False
    
# Define the main GUI class
class PDFConverterGUI:
    def __init__(self, master):
        # Initialize the main window (master)
        self.master = master
        # Set the title of the window
        master.title("PDF to DOCX Converter")
        # Set the initial size of the window
        master.geometry("400x200")

        # Initialize instance variables to store file paths
        self.pdf_file_path = ""
        self.docx_file_path = ""

        # Call the method to create the widgets for the GUI
        self.create_widgets()

    def create_widgets(self):
        # Create a frame to hold the file selection widgets
        file_frame = tk.Frame(self.master, padx=10, pady=10)
        # Pack the frame into the window, filling the horizontal space
        file_frame.pack(fill="x", expand=True)

        # Create a label for the "Select PDF File" text
        self.pdf_label = tk.Label(file_frame, text="Select PDF File:")
        # Pack the label to the left of the frame with padding
        self.pdf_label.pack(side="left", padx=(0, 10))

        # Create an entry widget to display the selected file path
        self.pdf_path_entry = tk.Entry(file_frame, width=30)
        # Pack the entry widget to the left, allowing it to expand
        self.pdf_path_entry.pack(side="left", fill="x", expand=True)

        # Create a button to trigger the file browsing
        self.browse_button = tk.Button(file_frame, text="Browse", command=self.browse_pdf)
        # Pack the browse button to the left with padding
        self.browse_button.pack(side="left", padx=(10, 0))

        # Create a separate frame for the conversion button
        convert_frame = tk.Frame(self.master, padx=10, pady=10)
        # Pack the conversion frame into the window
        convert_frame.pack(fill="x", expand=True)

        # Create the "Convert to DOCX" button
        self.convert_button = tk.Button(convert_frame, text="Convert to DOCX", command=self.start_conversion)
        # Pack the convert button into its frame
        self.convert_button.pack()

    def browse_pdf(self):
        # Open a file dialog to let the user select a PDF file
        self.pdf_file_path = filedialog.askopenfilename(
            defaultextension=".pdf",  # Set the default file extension
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]  # Specify the file types to show
        )
        # Check if a file was selected (the path is not an empty string)
        if self.pdf_file_path:
            # Clear any existing text in the entry widget
            self.pdf_path_entry.delete(0, tk.END)
            # Insert the selected file path into the entry widget
            self.pdf_path_entry.insert(0, self.pdf_file_path)

    def start_conversion(self):
        # Check if a PDF file has been selected
        if not self.pdf_file_path:
            # If not, show a warning message to the user
            messagebox.showwarning("Warning", "Please select a PDF file first.")
            return

        # Open a "Save As" file dialog to get the path for the output DOCX file
        self.docx_file_path = filedialog.asksaveasfilename(
            defaultextension=".docx",  # Set the default extension for the output file
            filetypes=[("Word Documents", "*.docx")]  # Specify the file types for saving
        )
        # Check if a save location was provided
        if self.docx_file_path:
            # Call the conversion function and check if it was successful
            if convert_pdf_to_docx(self.pdf_file_path, self.docx_file_path):
                # If conversion succeeded, show a success message
                messagebox.showinfo("Success", f"Successfully converted '{self.pdf_file_path}' to '{self.docx_file_path}'.")

# The main execution block
def main():
    # Create the main Tkinter window instance
    root = tk.Tk()
    # Create an instance of the GUI class, passing the main window to it
    app = PDFConverterGUI(root)
    # Start the Tkinter event loop, which waits for user actions
    root.mainloop()

# Entry point of the script
if __name__ == "__main__":
    main()

#the link for the code is in the description box.
#let us try.
#congrats you now have a pdf to docx converter