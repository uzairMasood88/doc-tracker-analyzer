
import matplotlib.pyplot as plt
import os

class DataVisualizer:
    """Creates visualizations for data analysis"""
    
    def __init__(self):
        """Initialize visualizer"""
        self.fig = None
        self.ax = None
        self.output_dir = "output"
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def create_bar_chart(self, data_dict, title, xlabel, ylabel):
        """
        Create a bar chart
        data_dict: dictionary with labels as keys, values as values
        """
        # Close previous figure if exists
        if self.fig:
            plt.close(self.fig)
        
        # Create figure
        self.fig, self.ax = plt.subplots(figsize=(12, 7))
        
        # Get data
        labels = list(data_dict.keys())
        values = list(data_dict.values())
        
        # Truncate long labels
        labels = [str(l)[:30] + "..." if len(str(l)) > 30 else str(l) 
                 for l in labels]
        
        # Create bars with color gradient
        colors = plt.cm.viridis([i/len(values) for i in range(len(values))])
        bars = self.ax.bar(labels, values, color=colors, edgecolor='black', linewidth=0.5)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            self.ax.text(bar.get_x() + bar.get_width()/2., height,
                        f'{int(height)}',
                        ha='center', va='bottom', fontsize=9)
        
        # Set labels and title
        self.ax.set_xlabel(xlabel, fontsize=12, fontweight='bold')
        self.ax.set_ylabel(ylabel, fontsize=12, fontweight='bold')
        self.ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        # Rotate x labels if needed
        if len(max(labels, key=len)) > 8 or len(labels) > 5:
            plt.xticks(rotation=45, ha='right')
        
        # Add grid for readability
        self.ax.grid(axis='y', alpha=0.3, linestyle='--')
        self.ax.set_axisbelow(True)
        
        # Adjust layout
        plt.tight_layout()
        
        return self.fig
    
    def create_horizontal_bar_chart(self, data_dict, title, xlabel, ylabel):
        """Create a horizontal bar chart for better label visibility"""
        # Close previous figure if exists
        if self.fig:
            plt.close(self.fig)
        
        # Create figure
        self.fig, self.ax = plt.subplots(figsize=(10, max(6, len(data_dict) * 0.4)))
        
        # Get data and sort
        items = sorted(data_dict.items(), key=lambda x: x[1])
        labels = [item[0] for item in items]
        values = [item[1] for item in items]
        
        # Truncate long labels
        labels = [str(l)[:40] + "..." if len(str(l)) > 40 else str(l) 
                 for l in labels]
        
        # Create horizontal bars
        colors = plt.cm.viridis([i/len(values) for i in range(len(values))])
        bars = self.ax.barh(labels, values, color=colors, edgecolor='black', linewidth=0.5)
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            self.ax.text(width, bar.get_y() + bar.get_height()/2.,
                        f' {int(width)}',
                        ha='left', va='center', fontsize=9)
        
        # Set labels and title
        self.ax.set_xlabel(xlabel, fontsize=12, fontweight='bold')
        self.ax.set_ylabel(ylabel, fontsize=12, fontweight='bold')
        self.ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        # Add grid
        self.ax.grid(axis='x', alpha=0.3, linestyle='--')
        self.ax.set_axisbelow(True)
        
        # Adjust layout
        plt.tight_layout()
        
        return self.fig
    
    def save_chart(self, filename):
        """Save current chart to file"""
        if self.fig:
            filepath = os.path.join(self.output_dir, filename)
            self.fig.savefig(filepath, dpi=150, bbox_inches='tight')
            print(f"Chart saved to {filepath}")
    
    def show_chart(self):
        """Display chart in window"""
        if self.fig:
            plt.show()
    
    def close_chart(self):
        """Close current chart"""
        if self.fig:
            plt.close(self.fig)
            self.fig = None
            self.ax = None