import os

def create_structure():
    """
    Creates a professional project structure for the 
    'Local Food Wastage Management System'.
    """
    project_name = "Food_Wastage_Management_System"
    
    # Define the directory structure
    structure = {
        "data": [
            "raw",          # Place providers_data.csv, claims_data.csv etc. here
            "processed"     # Cleaned data or exported reports
        ],
        "database": [
            "sql_scripts",  # Store schema.sql and queries.sql here
            "db_files"      # Store SQLite db file here (if not using MySQL server)
        ],
        "notebooks": [
            "01_Data_Cleaning_and_DB_Setup.ipynb",  # ETL process
            "02_Food_Wastage_Trends_EDA.ipynb"      # Analysis & Visualization
        ],
        "src": [
            "__init__.py",
            "database.py",      # Handles SQL Connection & CRUD operations
            "analytics.py",     # Logic for the 15 analysis queries
            "utils.py"          # Helper functions (authentication, formatting)
        ],
        "app": [
            "main.py",          # Streamlit Entry Point
            "pages"             # Multi-page app structure
        ],
        "assets": [
            "images",           # Logos/Architecture diagrams
            "css"               # Custom styling
        ]
    }

    print(f"🚀 Initializing Project: {project_name}")

    # Create directories and files
    for folder, contents in structure.items():
        os.makedirs(folder, exist_ok=True)
        print(f"📁 Created: {folder}/")
        
        for item in contents:
            path = os.path.join(folder, item)
            
            # If it's a file (ends with extension)
            if "." in item:
                if not os.path.exists(path):
                    with open(path, 'w') as f:
                        pass
                    print(f"  📄 Created file: {item}")
            # If it's a subfolder
            else:
                os.makedirs(path, exist_ok=True)
                print(f"  📂 Created subfolder: {item}/")

    # Create App Specific Files
    # 1. Main Streamlit App
    with open(os.path.join("app", "main.py"), 'w') as f:
        f.write("# Main Streamlit Entry Point\nimport streamlit as st\n\ndef main():\n    st.title('Local Food Wastage Management System')\n\nif __name__ == '__main__':\n    main()")

    # 2. SQL Schema Template
    with open(os.path.join("database", "sql_scripts", "schema.sql"), 'w') as f:
        f.write("-- SQL Schema definition for Providers, Receivers, FoodListings, Claims")

    # 3. Root Files
    root_files = {
        "README.md": "# Local Food Wastage Management System\nProject documentation.",
        "requirements.txt": "pandas\nnumpy\nstreamlit\nplotly\nsqlalchemy\nmysql-connector-python\npython-dotenv",
        ".gitignore": "venv/\n__pycache__/\n.ipynb_checkpoints/\ndata/raw/\n*.env\n*.db"
    }

    for filename, content in root_files.items():
        if not os.path.exists(filename):
            with open(filename, 'w') as f:
                f.write(content)
            print(f"📄 Created root file: {filename}")

    print("\n✅ Project Structure Created Successfully!")
    print("👉 Next Step: Place your dataset CSVs in 'data/raw/'")

if __name__ == "__main__":
    create_structure()