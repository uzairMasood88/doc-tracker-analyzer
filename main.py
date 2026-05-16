from data_loader import DataLoader
from analyzer import DocumentAnalyzer
from visualizer import DataVisualizer
from graph_generator import GraphGenerator

def print_menu():
    """Display main menu options"""
    print("\n" + "="*70)
    print(" "*20 + "DOCUMENT ANALYZER")
    print("="*70)
    print("  DATA MANAGEMENT")
    print("    1. Load data file")
    print("    2. Show statistics")
    print("    3. Show sample UUIDs (HELPFUL!)")
    print()
    print("  TASK 2: COUNTRY & CONTINENT ANALYSIS")
    print("    4. Task 2a - Views by country")
    print("    5. Task 2b - Views by continent")
    print()
    print("  TASK 3: BROWSER ANALYSIS")
    print("    6. Task 3a - Browser analysis (verbose)")
    print("    7. Task 3b - Browser analysis (simplified)")
    print()
    print("  TASK 4: READER PROFILES")
    print("    8. Task 4 - Top readers by reading time")
    print()
    print("  TASK 5: ALSO LIKES FUNCTIONALITY")
    print("    9. Task 5a - Get visitors for document")
    print("   10. Task 5b - Get documents for visitor")
    print("   11. Task 5d - Also likes (top 10)")
    print()
    print("  TASK 6: GRAPH GENERATION")
    print("   12. Task 6 - Generate also-likes graph")
    print()
    print("  TASK 7: GUI")
    print("   13. Task 7 - Launch GUI")
    print()
    print("   14. Exit")
    print("="*70)

def main():
    """Main program loop"""
    loader = None
    analyzer = None
    visualizer = DataVisualizer()
    graph_gen = GraphGenerator()
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (1-14): ").strip()
        
        if choice == '1':
            # Load data
            filepath = input("Enter data file path: ").strip()
            loader = DataLoader(filepath)
            data = loader.load_data()
            
            if data:
                analyzer = DocumentAnalyzer(data)
                print(f"\n✓ Data loaded successfully! ({len(data)} records)")
            else:
                print("\n✗ Failed to load data")
        
        elif choice == '2':
            # Show statistics
            if not analyzer:
                print("\n⚠ Please load data first (option 1)")
                continue
            
            stats = analyzer.get_document_stats()
            print("\n" + "="*50)
            print(" "*15 + "DATASET STATISTICS")
            print("="*50)
            for key, value in stats.items():
                print(f"  {key:20s}: {value:,}")
            print("="*50)
        
        elif choice == '3':
            # Show sample UUIDs
            if not analyzer:
                print("\n Please load data first (option 1)")
                continue
            
            analyzer.print_sample_uuids(10)
        
        elif choice == '4':
            # Task 2a: Views by country
            if not analyzer:
                print("\n Please load data first (option 1)")
                continue
            
            doc_id = input("Enter document UUID: ").strip()
            results = analyzer.count_by_country(doc_id)
            
            if results:
                print("\n=== TASK 2A: VIEWS BY COUNTRY ===")
                sorted_results = sorted(results.items(), key=lambda x: x[1], reverse=True)
                for i, (country, count) in enumerate(sorted_results[:20], 1):
                    print(f"{i:2d}. {country:20s}: {count:5d}")
                
                visualizer.create_bar_chart(
                    dict(sorted_results[:10]),
                    f"Views by Country - {doc_id[:12]}...",
                    "Country",
                    "Views"
                )
                visualizer.show_chart()
            else:
                print("\n✗ No data found for this document")
        
        elif choice == '5':
            # Task 2b: Views by continent
            if not analyzer:
                print("\n Please load data first (option 1)")
                continue
            
            doc_id = input("Enter document UUID: ").strip()
            results = analyzer.count_by_continent(doc_id)
            
            if results:
                print("\n=== TASK 2B: VIEWS BY CONTINENT ===")
                for continent, count in sorted(results.items(), key=lambda x: x[1], reverse=True):
                    print(f"{continent:20s}: {count:5d}")
                
                visualizer.create_bar_chart(
                    results,
                    f"Views by Continent - {doc_id[:12]}...",
                    "Continent",
                    "Views"
                )
                visualizer.show_chart()
            else:
                print("\n✗ No data found for this document")
        
        elif choice == '6':
            # Task 3a: Browser analysis (verbose)
            if not analyzer:
                print("\n⚠ Please load data first (option 1)")
                continue
            
            results = analyzer.count_browsers_verbose()
            print("\n=== TASK 3A: BROWSER ANALYSIS (VERBOSE) ===")
            sorted_browsers = sorted(results.items(), key=lambda x: x[1], reverse=True)
            
            for i, (browser, count) in enumerate(sorted_browsers[:30], 1):
                browser_display = browser[:55] + "..." if len(browser) > 55 else browser
                print(f"{i:2d}. {count:5d} - {browser_display}")
            
            top_10 = dict(sorted_browsers[:10])
            visualizer.create_horizontal_bar_chart(
                top_10,
                "Browser Usage (Verbose) - Top 10",
                "Views",
                "Browser String"
            )
            visualizer.show_chart()
        
        elif choice == '7':
            # Task 3b: Browser analysis (simplified)
            if not analyzer:
                print("\n⚠ Please load data first (option 1)")
                continue
            
            results = analyzer.count_browsers_simplified()
            print("\n=== TASK 3B: BROWSER ANALYSIS (SIMPLIFIED) ===")
            for browser, count in sorted(results.items(), key=lambda x: x[1], reverse=True):
                print(f"{browser:20s}: {count:6d}")
            
            visualizer.create_bar_chart(
                results,
                "Browser Usage (Simplified)",
                "Browser",
                "Views"
            )
            visualizer.show_chart()
        
        elif choice == '8':
            # Task 4: Top readers
            if not analyzer:
                print("\n⚠ Please load data first (option 1)")
                continue
            
            n = int(input("How many top readers? (default 10): ").strip() or "10")
            results = analyzer.get_top_readers(n)
            
            print(f"\n=== TASK 4: TOP {n} READERS ===")
            for i, (uuid, time) in enumerate(results, 1):
                print(f"{i:3d}. {uuid[-16:]:20s}: {time:8d} seconds")
        
        elif choice == '9':
            # Task 5a: Get visitors for document
            if not analyzer:
                print("\n⚠ Please load data first (option 1)")
                continue
            
            doc_id = input("Enter document UUID: ").strip()
            visitors = analyzer.get_visitors_for_document(doc_id)
            
            print(f"\n=== TASK 5A: VISITORS FOR DOCUMENT ===")
            print(f"Document: {doc_id}")
            print(f"Total visitors: {len(visitors)}")
            print("\nFirst 10 visitors:")
            for i, visitor in enumerate(visitors[:10], 1):
                print(f"{i:2d}. {visitor}")
        
        elif choice == '10':
            # Task 5b: Get documents for visitor
            if not analyzer:
                print("\n Please load data first (option 1)")
                continue
            
            visitor_id = input("Enter visitor UUID: ").strip()
            documents = analyzer.get_documents_for_visitor(visitor_id)
            
            print(f"\n=== TASK 5B: DOCUMENTS FOR VISITOR ===")
            print(f"Visitor: {visitor_id}")
            print(f"Total documents: {len(documents)}")
            print("\nFirst 10 documents:")
            for i, doc in enumerate(documents[:10], 1):
                print(f"{i:2d}. {doc}")
        
        elif choice == '11':
            # Task 5d: Also likes
            if not analyzer:
                print("\n⚠ Please load data first (option 1)")
                continue
            
            doc_id = input("Enter document UUID: ").strip()
            visitor_id = input("Enter visitor UUID (optional, press Enter to skip): ").strip()
            visitor_id = visitor_id if visitor_id else None
            
            results = analyzer.get_also_likes_top_n(doc_id, visitor_id, 10)
            
            print(f"\n=== TASK 5D: ALSO LIKES (TOP 10) ===")
            print(f"Document: {doc_id}")
            if visitor_id:
                print(f"Visitor: {visitor_id}")
            print()
            
            if results:
                for i, (doc, reader_count) in enumerate(results, 1):
                    print(f"{i:2d}. {doc:40s} ({reader_count:3d} common readers)")
            else:
                print("No related documents found")
        
        elif choice == '12':
            # Task 6: Generate also-likes graph
            if not analyzer:
                print("\n⚠ Please load data first (option 1)")
                continue
            
            doc_id = input("Enter document UUID: ").strip()
            visitor_id = input("Enter visitor UUID (optional, press Enter to skip): ").strip()
            visitor_id = visitor_id if visitor_id else None
            
            print("\n=== TASK 6: ALSO LIKES GRAPH ===")
            print("Generating graph...")
            
            graph_data = analyzer.get_also_likes_graph_data(doc_id, visitor_id, 10)
            dot_file, image_file, success = graph_gen.generate_also_likes_graph(
                graph_data, 
                f"also_likes_{doc_id[:8]}"
            )
            
            print(f"\n✓ Graph files created:")
            print(f"  DOT: {dot_file}")
            if image_file:
                print(f"  Image: {image_file}")
            
            if success:
                graph_gen.display_graph(image_file)
        
        elif choice == '13':
            # Task 7: Launch GUI
            print("\n=== TASK 7: LAUNCHING GUI ===")
            from gui import launch_gui
            launch_gui()
        
        elif choice == '14':
            # Exit
            print("\n" + "="*50)
            print("Thank you for using Document Analyzer!")
            print("="*50)
            break
        
        else:
            print("\n Invalid choice! Please enter a number between 1-14")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()