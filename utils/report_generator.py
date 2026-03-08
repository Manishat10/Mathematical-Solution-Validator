import pandas as pd

def generate_report(results, output_file="validation_report.csv"):
    """
    Generates a Pandas DataFrame from the results, prints a table, and saves to CSV.
    results: List of dicts with keys: 'Problem Type', 'Problem', 'Proposed Solution', 'Correct Result', 'Validation Status'
    """
    df = pd.DataFrame(results)
    
    # Save to CSV
    df.to_csv(output_file, index=False)
    
    # Print the table
    print("\nValidation Report:")
    
    if not results:
        print("No results to report.")
        return

    header = df.columns.tolist()
    
    # Calculate widths
    widths = [len(h) for h in header]
    for row in results:
        for i, h in enumerate(header):
            val_str = str(row[h])
            widths[i] = max(widths[i], len(val_str))
            
    # Print table
    row_format = "| " + " | ".join(f"{{:<{w}}}" for w in widths) + " |"
    separator = "+" + "+".join(f"-" * (w + 2) for w in widths) + "+"
    
    print(separator)
    print(row_format.format(*header))
    print(separator)
    for row in results:
        print(row_format.format(*(str(row[h]) for h in header)))
    print(separator)
    
    print(f"\nReport saved to: {output_file}\n")
