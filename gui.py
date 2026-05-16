import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, simpledialog
from data_loader import DataLoader
from analyzer import DocumentAnalyzer
from visualizer import DataVisualizer
from graph_generator import GraphGenerator
import random

class DocumentAnalyzerGUI:
    """Complete GUI for document analyzer with all tasks"""
    
    def __init__(self, root):
        """Initialize GUI"""
        self.root = root
        self.root.title("Document Analyzer - Professional Edition")
        self.root.geometry("1000x750")
        
        self.loader = None
        self.analyzer = None
        self.visualizer = DataVisualizer()
        self.graph_gen = GraphGenerator()
        
        # Store current selected UUIDs
        self.current_doc_uuid = None
        self.current_visitor_uuid = None
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Title
        title = tk.Label(
            self.root,
            text="Document Tracking Data Analyzer",
            font=("Arial", 18, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=10
        )
        title.pack(fill='x')
        
        # File selection frame
        file_frame = tk.LabelFrame(self.root, text="Data File", padx=10, pady=10)
        file_frame.pack(pady=10, padx=10, fill='x')
        
        tk.Label(file_frame, text="File:").pack(side='left')
        
        self.file_entry = tk.Entry(file_frame, width=50)
        self.file_entry.pack(side='left', padx=5)
        
        tk.Button(
            file_frame,
            text="Browse",
            command=self.browse_file,
            bg="#3498db",
            fg="white"
        ).pack(side='left', padx=5)
        
        tk.Button(
            file_frame,
            text="Load Data",
            command=self.load_data,
            bg="#27ae60",
            fg="white",
            font=("Arial", 10, "bold")
        ).pack(side='left')
        
        # Statistics frame
        stats_frame = tk.LabelFrame(self.root, text="Dataset Statistics", padx=10, pady=10)
        stats_frame.pack(pady=10, padx=10, fill='x')
        
        self.stats_label = tk.Label(
            stats_frame,
            text="No data loaded yet",
            justify='left',
            font=("Courier", 10)
        )
        self.stats_label.pack()
        
        # UUID Selection Frame
        uuid_frame = tk.LabelFrame(self.root, text="UUID Selection", padx=10, pady=10)
        uuid_frame.pack(pady=10, padx=10, fill='x')
        
        # Document UUID row
        doc_row = tk.Frame(uuid_frame)
        doc_row.pack(fill='x', pady=5)
        
        tk.Label(doc_row, text="Document UUID:", width=15, anchor='w').pack(side='left')
        
        self.doc_uuid_label = tk.Label(
            doc_row,
            text="None selected",
            bg="#ecf0f1",
            fg="#7f8c8d",
            width=50,
            anchor='w',
            relief='sunken',
            padx=5
        )
        self.doc_uuid_label.pack(side='left', padx=5)
        
        tk.Button(
            doc_row,
            text="🎲 Pick Random Doc",
            command=self.pick_random_document,
            bg="#e67e22",
            fg="white",
            font=("Arial", 9, "bold")
        ).pack(side='left', padx=2)
        
        tk.Button(
            doc_row,
            text="✏️ Manual",
            command=self.manual_doc_uuid,
            bg="#95a5a6",
            fg="white"
        ).pack(side='left', padx=2)
        
        # Visitor UUID row
        visitor_row = tk.Frame(uuid_frame)
        visitor_row.pack(fill='x', pady=5)
        
        tk.Label(visitor_row, text="Visitor UUID:", width=15, anchor='w').pack(side='left')
        
        self.visitor_uuid_label = tk.Label(
            visitor_row,
            text="None selected (optional)",
            bg="#ecf0f1",
            fg="#7f8c8d",
            width=50,
            anchor='w',
            relief='sunken',
            padx=5
        )
        self.visitor_uuid_label.pack(side='left', padx=5)
        
        tk.Button(
            visitor_row,
            text="🎲 Pick Random Visitor",
            command=self.pick_random_visitor,
            bg="#9b59b6",
            fg="white",
            font=("Arial", 9, "bold")
        ).pack(side='left', padx=2)
        
        tk.Button(
            visitor_row,
            text="✏️ Manual",
            command=self.manual_visitor_uuid,
            bg="#95a5a6",
            fg="white"
        ).pack(side='left', padx=2)
        
        tk.Button(
            visitor_row,
            text="✖ Clear",
            command=self.clear_visitor_uuid,
            bg="#c0392b",
            fg="white"
        ).pack(side='left', padx=2)
        
        # Analysis tasks frame
        task_frame = tk.LabelFrame(self.root, text="Analysis Tasks", padx=10, pady=10)
        task_frame.pack(pady=10, padx=10, fill='both', expand=True)
        
        # Create rows of buttons
        row1 = tk.Frame(task_frame)
        row1.pack(fill='x', pady=5)
        
        tk.Button(
            row1,
            text="Task 2a: Country Views",
            command=self.task_2a,
            width=20,
            bg="#e74c3c",
            fg="white"
        ).pack(side='left', padx=5)
        
        tk.Button(
            row1,
            text="Task 2b: Continent Views",
            command=self.task_2b,
            width=20,
            bg="#e74c3c",
            fg="white"
        ).pack(side='left', padx=5)
        
        tk.Button(
            row1,
            text="Task 3a: Browsers (Verbose)",
            command=self.task_3a,
            width=20,
            bg="#9b59b6",
            fg="white"
        ).pack(side='left', padx=5)
        
        tk.Button(
            row1,
            text="Task 3b: Browsers (Simple)",
            command=self.task_3b,
            width=20,
            bg="#9b59b6",
            fg="white"
        ).pack(side='left', padx=5)
        
        row2 = tk.Frame(task_frame)
        row2.pack(fill='x', pady=5)
        
        tk.Button(
            row2,
            text="Task 4: Top Readers",
            command=self.task_4,
            width=20,
            bg="#f39c12",
            fg="white"
        ).pack(side='left', padx=5)
        
        tk.Button(
            row2,
            text="Task 5d: Also Likes",
            command=self.task_5d,
            width=20,
            bg="#16a085",
            fg="white"
        ).pack(side='left', padx=5)
        
        tk.Button(
            row2,
            text="Task 6: Also Likes Graph",
            command=self.task_6,
            width=20,
            bg="#2980b9",
            fg="white"
        ).pack(side='left', padx=5)
        
        tk.Button(
            row2,
            text="Clear Results",
            command=self.clear_results,
            width=20,
            bg="#95a5a6",
            fg="white"
        ).pack(side='left', padx=5)
        
        # Results display
        result_frame = tk.LabelFrame(self.root, text="Results", padx=10, pady=10)
        result_frame.pack(pady=10, padx=10, fill='both', expand=True)
        
        self.result_text = scrolledtext.ScrolledText(
            result_frame,
            width=100,
            height=12,
            font=("Courier", 9),
            bg="#ecf0f1"
        )
        self.result_text.pack(fill='both', expand=True)
    
    def browse_file(self):
        """Open file browser"""
        filename = filedialog.askopenfilename(
            title="Select JSON Data File",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            self.file_entry.delete(0, tk.END)
            self.file_entry.insert(0, filename)
    
    def load_data(self):
        """Load data from selected file"""
        filepath = self.file_entry.get()
        if not filepath:
            messagebox.showwarning("Warning", "Please select a file first!")
            return
        
        self.result_text.delete('1.0', 'end')
        self.result_text.insert('end', "Loading data...\n")
        self.root.update()
        
        self.loader = DataLoader(filepath)
        data = self.loader.load_data()
        
        if data:
            self.analyzer = DocumentAnalyzer(data)
            stats = self.analyzer.get_document_stats()
            
            # Update statistics display
            stats_text = f"""Records: {stats['total_records']:,}
Documents: {stats['unique_documents']:,}
Visitors: {stats['unique_visitors']:,}
Countries: {stats['unique_countries']:,}"""
            
            self.stats_label.config(text=stats_text)
            self.result_text.insert('end', "\n✓ Data loaded successfully!\n")
            self.result_text.insert('end', f"✓ {len(data):,} records ready for analysis\n")
            self.result_text.insert('end', "\n💡 TIP: Use 'Pick Random Doc' button to select a document!\n")
            messagebox.showinfo("Success", f"Loaded {len(data):,} records successfully!")
            
            # Reset UUID selections
            self.current_doc_uuid = None
            self.current_visitor_uuid = None
            self.update_uuid_displays()
        else:
            messagebox.showerror("Error", "Failed to load data file!")
    
    def pick_random_document(self):
        """Pick a random popular document"""
        if not self.check_data_loaded():
            return
        
        # Get popular documents (more likely to have interesting data)
        popular_docs = self.analyzer.get_popular_documents(20)
        
        if not popular_docs:
            messagebox.showwarning("Warning", "No documents found in dataset!")
            return
        
        # Pick a random one from top 20
        doc_uuid, view_count = random.choice(popular_docs)
        self.current_doc_uuid = doc_uuid
        self.update_uuid_displays()
        
        self.result_text.delete('1.0', 'end')
        self.result_text.insert('end', "🎲 Random Document Selected!\n")
        self.result_text.insert('end', "="*60 + "\n")
        self.result_text.insert('end', f"Document UUID: {doc_uuid}\n")
        self.result_text.insert('end', f"View Count: {view_count}\n")
        self.result_text.insert('end', "\n✓ You can now run any task that needs a document UUID!\n")
    
    def pick_random_visitor(self):
        """Pick a random active visitor"""
        if not self.check_data_loaded():
            return
        
        # Get active visitors
        visitor_uuids = self.analyzer.get_all_visitor_uuids(100)
        
        if not visitor_uuids:
            messagebox.showwarning("Warning", "No visitors found in dataset!")
            return
        
        # Pick a random one
        visitor_uuid = random.choice(visitor_uuids)
        self.current_visitor_uuid = visitor_uuid
        self.update_uuid_displays()
        
        self.result_text.delete('1.0', 'end')
        self.result_text.insert('end', "🎲 Random Visitor Selected!\n")
        self.result_text.insert('end', "="*60 + "\n")
        self.result_text.insert('end', f"Visitor UUID: {visitor_uuid}\n")
        self.result_text.insert('end', "\n✓ You can now run tasks 5d and 6 with this visitor!\n")
    
    def manual_doc_uuid(self):
        """Manually enter document UUID"""
        if not self.check_data_loaded():
            return
        
        doc_id = simpledialog.askstring(
            "Manual Document UUID",
            "Enter document UUID:"
        )
        
        if doc_id:
            self.current_doc_uuid = doc_id
            self.update_uuid_displays()
            self.result_text.delete('1.0', 'end')
            self.result_text.insert('end', f"✓ Document UUID set to: {doc_id}\n")
    
    def manual_visitor_uuid(self):
        """Manually enter visitor UUID"""
        if not self.check_data_loaded():
            return
        
        visitor_id = simpledialog.askstring(
            "Manual Visitor UUID",
            "Enter visitor UUID:"
        )
        
        if visitor_id:
            self.current_visitor_uuid = visitor_id
            self.update_uuid_displays()
            self.result_text.delete('1.0', 'end')
            self.result_text.insert('end', f"✓ Visitor UUID set to: {visitor_id}\n")
    
    def clear_visitor_uuid(self):
        """Clear visitor UUID"""
        self.current_visitor_uuid = None
        self.update_uuid_displays()
        self.result_text.delete('1.0', 'end')
        self.result_text.insert('end', "✓ Visitor UUID cleared\n")
    
    def update_uuid_displays(self):
        """Update the UUID display labels"""
        if self.current_doc_uuid:
            display_doc = self.current_doc_uuid[:45] + "..." if len(self.current_doc_uuid) > 45 else self.current_doc_uuid
            self.doc_uuid_label.config(text=display_doc, fg="#27ae60", font=("Courier", 9, "bold"))
        else:
            self.doc_uuid_label.config(text="None selected", fg="#7f8c8d", font=("Courier", 9))
        
        if self.current_visitor_uuid:
            display_visitor = self.current_visitor_uuid[:45] + "..." if len(self.current_visitor_uuid) > 45 else self.current_visitor_uuid
            self.visitor_uuid_label.config(text=display_visitor, fg="#9b59b6", font=("Courier", 9, "bold"))
        else:
            self.visitor_uuid_label.config(text="None selected (optional)", fg="#7f8c8d", font=("Courier", 9))
    
    def check_data_loaded(self):
        """Check if data is loaded"""
        if not self.analyzer:
            messagebox.showwarning("Warning", "Please load data first!")
            return False
        return True
    
    def task_2a(self):
        """Task 2a: Views by country"""
        if not self.check_data_loaded():
            return
        
        if not self.current_doc_uuid:
            messagebox.showwarning("Warning", "Please select a document UUID first!\nUse 'Pick Random Doc' button.")
            return
        
        results = self.analyzer.count_by_country(self.current_doc_uuid)
        
        if results:
            self.result_text.delete('1.0', 'end')
            self.result_text.insert('end', "=== TASK 2A: VIEWS BY COUNTRY ===\n")
            self.result_text.insert('end', f"Document: {self.current_doc_uuid}\n")
            self.result_text.insert('end', "="*60 + "\n\n")
            
            sorted_results = sorted(results.items(), key=lambda x: x[1], reverse=True)
            for i, (country, count) in enumerate(sorted_results[:20], 1):
                self.result_text.insert('end', f"{i:2d}. {country:20s}: {count:5d}\n")
            
            # Show chart
            top_10 = dict(sorted_results[:10])
            self.visualizer.create_bar_chart(
                top_10,
                f"Views by Country - Doc: {self.current_doc_uuid[:8]}...",
                "Country",
                "Views"
            )
            self.visualizer.show_chart()
        else:
            messagebox.showinfo("Info", "No data found for this document")
    
    def task_2b(self):
        """Task 2b: Views by continent"""
        if not self.check_data_loaded():
            return
        
        if not self.current_doc_uuid:
            messagebox.showwarning("Warning", "Please select a document UUID first!\nUse 'Pick Random Doc' button.")
            return
        
        results = self.analyzer.count_by_continent(self.current_doc_uuid)
        
        if results:
            self.result_text.delete('1.0', 'end')
            self.result_text.insert('end', "=== TASK 2B: VIEWS BY CONTINENT ===\n")
            self.result_text.insert('end', f"Document: {self.current_doc_uuid}\n")
            self.result_text.insert('end', "="*60 + "\n\n")
            
            sorted_results = sorted(results.items(), key=lambda x: x[1], reverse=True)
            for continent, count in sorted_results:
                self.result_text.insert('end', f"{continent:20s}: {count:5d}\n")
            
            # Show chart
            self.visualizer.create_bar_chart(
                results,
                f"Views by Continent - Doc: {self.current_doc_uuid[:8]}...",
                "Continent",
                "Views"
            )
            self.visualizer.show_chart()
        else:
            messagebox.showinfo("Info", "No data found for this document")
    
    def task_3a(self):
        """Task 3a: Browser analysis (verbose)"""
        if not self.check_data_loaded():
            return
        
        results = self.analyzer.count_browsers_verbose()
        
        self.result_text.delete('1.0', 'end')
        self.result_text.insert('end', "=== TASK 3A: BROWSER ANALYSIS (VERBOSE) ===\n")
        self.result_text.insert('end', "="*60 + "\n\n")
        
        sorted_results = sorted(results.items(), key=lambda x: x[1], reverse=True)
        for i, (browser, count) in enumerate(sorted_results[:30], 1):
            browser_display = browser[:50] + "..." if len(browser) > 50 else browser
            self.result_text.insert('end', f"{i:2d}. {count:5d} - {browser_display}\n")
        
        # Show chart for top 10
        top_10 = dict(sorted_results[:10])
        # Shorten browser names for display
        top_10_short = {(b[:30]+"..." if len(b) > 30 else b):c for b,c in top_10.items()}
        
        self.visualizer.create_bar_chart(
            top_10_short,
            "Browser Usage (Verbose) - Top 10",
            "Browser String",
            "Views"
        )
        self.visualizer.show_chart()
    
    def task_3b(self):
        """Task 3b: Browser analysis (simplified)"""
        if not self.check_data_loaded():
            return
        
        results = self.analyzer.count_browsers_simplified()
        
        self.result_text.delete('1.0', 'end')
        self.result_text.insert('end', "=== TASK 3B: BROWSER ANALYSIS (SIMPLIFIED) ===\n")
        self.result_text.insert('end', "="*60 + "\n\n")
        
        sorted_results = sorted(results.items(), key=lambda x: x[1], reverse=True)
        for browser, count in sorted_results:
            self.result_text.insert('end', f"{browser:20s}: {count:6d}\n")
        
        # Show chart
        self.visualizer.create_bar_chart(
            results,
            "Browser Usage (Simplified)",
            "Browser",
            "Views"
        )
        self.visualizer.show_chart()
    
    def task_4(self):
        """Task 4: Top readers"""
        if not self.check_data_loaded():
            return
        
        n = simpledialog.askinteger(
            "Task 4: Top Readers",
            "How many top readers to show?",
            initialvalue=10,
            minvalue=1,
            maxvalue=100
        )
        
        if n:
            results = self.analyzer.get_top_readers(n)
            
            self.result_text.delete('1.0', 'end')
            self.result_text.insert('end', f"=== TASK 4: TOP {n} READERS ===\n")
            self.result_text.insert('end', "="*60 + "\n\n")
            
            for i, (uuid, time) in enumerate(results, 1):
                uuid_short = uuid[-16:] if len(uuid) > 16 else uuid
                self.result_text.insert('end', f"{i:3d}. {uuid_short:20s}: {time:8d} seconds\n")
    
    def task_5d(self):
        """Task 5d: Also likes functionality"""
        if not self.check_data_loaded():
            return
        
        if not self.current_doc_uuid:
            messagebox.showwarning("Warning", "Please select a document UUID first!\nUse 'Pick Random Doc' button.")
            return
        
        results = self.analyzer.get_also_likes_top_n(
            self.current_doc_uuid, 
            self.current_visitor_uuid, 
            10
        )
        
        self.result_text.delete('1.0', 'end')
        self.result_text.insert('end', "=== TASK 5D: ALSO LIKES (TOP 10) ===\n")
        self.result_text.insert('end', f"Document: {self.current_doc_uuid}\n")
        if self.current_visitor_uuid:
            self.result_text.insert('end', f"Visitor: {self.current_visitor_uuid}\n")
        self.result_text.insert('end', "="*60 + "\n\n")
        
        if not results:
            self.result_text.insert('end', "No related documents found.\n")
            return
        
        for i, (doc, reader_count) in enumerate(results, 1):
            self.result_text.insert('end', 
                f"{i:2d}. {doc:40s} ({reader_count:3d} common readers)\n")
    
    def task_6(self):
        """Task 6: Generate also-likes graph"""
        if not self.check_data_loaded():
            return
        
        if not self.current_doc_uuid:
            messagebox.showwarning("Warning", "Please select a document UUID first!\nUse 'Pick Random Doc' button.")
            return
        
        self.result_text.delete('1.0', 'end')
        self.result_text.insert('end', "=== TASK 6: ALSO LIKES GRAPH ===\n")
        self.result_text.insert('end', f"Document: {self.current_doc_uuid}\n")
        if self.current_visitor_uuid:
            self.result_text.insert('end', f"Visitor: {self.current_visitor_uuid}\n")
        self.result_text.insert('end', "="*60 + "\n\n")
        self.result_text.insert('end', "Generating graph...\n")
        self.root.update()
        
        # Get graph data
        graph_data = self.analyzer.get_also_likes_graph_data(
            self.current_doc_uuid, 
            self.current_visitor_uuid, 
            10
        )
        
        # Generate graph
        dot_file, image_file, success = self.graph_gen.generate_also_likes_graph(
            graph_data, 
            f"also_likes_{self.current_doc_uuid[:8]}"
        )
        
        self.result_text.insert('end', f"\n✓ DOT file: {dot_file}\n")
        
        if success and image_file:
            self.result_text.insert('end', f"✓ Image file: {image_file}\n")
            self.result_text.insert('end', "\nAttempting to display graph...\n")
            self.root.update()
            
            # Try to display
            if self.graph_gen.display_graph(image_file):
                self.result_text.insert('end', "✓ Graph displayed successfully!\n")
                messagebox.showinfo("Success", 
                    f"Graph generated and displayed!\n\nFiles saved in output/ directory\n\nImage: {image_file}")
            else:
                self.result_text.insert('end', f"\n⚠ Could not auto-display graph.\n")
                self.result_text.insert('end', f"Please open manually: {image_file}\n")
                messagebox.showinfo("Graph Generated", 
                    f"Graph generated successfully!\n\nPlease open manually:\n{image_file}")
        else:
            self.result_text.insert('end', "\n⚠ Could not generate image file.\n")
            self.result_text.insert('end', "Check if graphviz is installed.\n")
            messagebox.showwarning("Warning", 
                "DOT file created but could not generate image.\n\n" +
                "Please install graphviz:\n" +
                "  Linux: sudo apt-get install graphviz\n" +
                "  Windows: Download from graphviz.org\n" +
                "  macOS: brew install graphviz")
    
    def clear_results(self):
        """Clear results display"""
        self.result_text.delete('1.0', 'end')

def launch_gui():
    """Launch the GUI application"""
    root = tk.Tk()
    app = DocumentAnalyzerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    launch_gui()