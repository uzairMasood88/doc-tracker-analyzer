"""
Graph generator for also-likes visualization
Creates DOT format graphs for graphviz
IMPROVED: Better display with PNG fallback and cross-platform support
"""

import os
import subprocess
import sys

class GraphGenerator:
    """Generates DOT format graphs for document relationships"""
    
    def __init__(self):
        """Initialize graph generator"""
        self.output_dir = "output"
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def shorten_uuid(self, uuid, length=4):
        """Shorten UUID to last N hex digits"""
        if uuid and len(uuid) >= length:
            return uuid[-length:]
        return uuid if uuid else "none"
    
    def generate_also_likes_graph(self, graph_data, output_name="also_likes"):
        """
        Generate DOT graph for also-likes relationships (Task 6)
        
        Args:
            graph_data: dict from analyzer.get_also_likes_graph_data()
            output_name: base name for output files
        
        Returns:
            tuple: (dot_file_path, image_file_path, success)
        """
        input_doc = graph_data['input_doc']
        input_visitor = graph_data['input_visitor']
        also_docs = graph_data['also_docs']
        doc_readers = graph_data['doc_readers']
        
        # Build DOT content
        dot_lines = [
            'digraph AlsoLikes {',
            '    rankdir=LR;',
            '    node [shape=box];',
            '    bgcolor="white";',
            '',
            '    // Subgraph for readers',
            '    subgraph cluster_readers {',
            '        label="Readers";',
            '        style=filled;',
            '        color=lightgrey;',
            '        node [shape=ellipse, style=filled, fillcolor=white];',
            ''
        ]
        
        # Get all relevant readers
        all_readers = set()
        for doc in [input_doc] + also_docs:
            if doc in doc_readers:
                all_readers.update(doc_readers[doc])
        
        # Add reader nodes
        for reader in all_readers:
            short_reader = self.shorten_uuid(reader)
            if reader == input_visitor:
                # Highlight input visitor
                dot_lines.append(f'        "{short_reader}" [fillcolor=lightgreen];')
            else:
                dot_lines.append(f'        "{short_reader}";')
        
        dot_lines.extend([
            '    }',
            '',
            '    // Subgraph for documents',
            '    subgraph cluster_docs {',
            '        label="Documents";',
            '        style=filled;',
            '        color=lightblue;',
            '        node [shape=box, style=filled, fillcolor=white];',
            ''
        ])
        
        # Add document nodes
        short_input = self.shorten_uuid(input_doc)
        dot_lines.append(f'        "{short_input}" [fillcolor=lightgreen];')
        
        for doc in also_docs:
            short_doc = self.shorten_uuid(doc)
            dot_lines.append(f'        "{short_doc}";')
        
        dot_lines.extend([
            '    }',
            '',
            '    // Edges (reader -> document relationships)',
            ''
        ])
        
        # Add edges
        for doc in [input_doc] + also_docs:
            short_doc = self.shorten_uuid(doc)
            if doc in doc_readers:
                for reader in doc_readers[doc]:
                    if reader in all_readers:
                        short_reader = self.shorten_uuid(reader)
                        dot_lines.append(f'    "{short_reader}" -> "{short_doc}";')
        
        # Add size annotation
        dot_lines.extend([
            '',
            f'    labelloc="b";',
            f'    label="Also Likes Graph\\nInput: {short_input}";',
            '}'
        ])
        
        # Write DOT file
        dot_file = os.path.join(self.output_dir, f"{output_name}.dot")
        with open(dot_file, 'w') as f:
            f.write('\n'.join(dot_lines))
        
        print(f"\n✓ DOT file created: {dot_file}")
        
        # Try to generate image files
        image_file = None
        success = False
        
        # Check if graphviz is installed
        if not self._check_graphviz():
            print("\n⚠ WARNING: Graphviz not found!")
            print("  Install: sudo apt-get install graphviz")
            print("  Or download from: https://graphviz.org/download/")
            return dot_file, None, False
        
        # Try PNG first (best compatibility)
        png_file = os.path.join(self.output_dir, f"{output_name}.png")
        if self._generate_image(dot_file, png_file, 'png'):
            image_file = png_file
            success = True
            print(f"✓ PNG file created: {png_file}")
        
        # Try PS as fallback
        if not success:
            ps_file = os.path.join(self.output_dir, f"{output_name}.ps")
            if self._generate_image(dot_file, ps_file, 'ps'):
                image_file = ps_file
                success = True
                print(f"✓ PS file created: {ps_file}")
        
        # Try PDF as alternative
        if success:
            pdf_file = os.path.join(self.output_dir, f"{output_name}.pdf")
            if self._generate_image(dot_file, pdf_file, 'pdf'):
                print(f"✓ PDF file created: {pdf_file}")
        
        return dot_file, image_file, success
    
    def _check_graphviz(self):
        """Check if graphviz dot command is available"""
        try:
            subprocess.run(['dot', '-V'], 
                         capture_output=True, 
                         check=True, 
                         timeout=5)
            return True
        except (FileNotFoundError, subprocess.SubprocessError):
            return False
    
    def _generate_image(self, dot_file, output_file, format):
        """Generate image from DOT file"""
        try:
            subprocess.run(['dot', f'-T{format}', '-o', output_file, dot_file], 
                         check=True, 
                         capture_output=True,
                         timeout=30)
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error generating {format}: {e.stderr.decode()}")
            return False
        except subprocess.TimeoutExpired:
            print(f"Timeout generating {format}")
            return False
        except Exception as e:
            print(f"Unexpected error generating {format}: {e}")
            return False
    
    def display_graph(self, image_file):
        """
        Try to display the generated graph with better cross-platform support
        """
        if not image_file or not os.path.exists(image_file):
            print(f"\n⚠ Cannot display: File not found or not generated")
            return False
        
        print(f"\n📊 Attempting to display: {image_file}")
        
        # Different viewers for different platforms
        if sys.platform.startswith('win'):
            # Windows
            viewers = ['start']
            shell = True
        elif sys.platform.startswith('darwin'):
            # macOS
            viewers = ['open']
            shell = False
        else:
            # Linux
            viewers = ['xdg-open', 'eog', 'display', 'feh', 'gpicview', 'evince', 'gv']
            shell = False
        
        # Try each viewer
        for viewer in viewers:
            try:
                if shell:
                    # Windows needs shell=True
                    subprocess.Popen([viewer, image_file], shell=True)
                else:
                    # Unix-like systems
                    subprocess.Popen([viewer, image_file], 
                                   stdout=subprocess.DEVNULL, 
                                   stderr=subprocess.DEVNULL)
                print(f"✓ Opened with: {viewer}")
                return True
            except (FileNotFoundError, OSError):
                continue
        
        # If all viewers fail
        print(f"\n⚠ Could not find a suitable image viewer.")
        print(f"📁 Please open manually: {os.path.abspath(image_file)}")
        return False