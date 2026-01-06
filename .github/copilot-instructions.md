# CSV Visualizer Web App - AI Agent Instructions

## Architecture Overview
This is a simple Flask-based web application for CSV data visualization with a vanilla JavaScript frontend.

**Key Components:**
- `backend/app.py`: Flask server handling file uploads and plot generation
- `frontend/index.html`: Single-page HTML/JS interface for user interaction
- `backend/uploads/`: Temporary storage for uploaded CSV files
- `backend/static/plots/`: Generated plot images served statically

**Data Flow:**
1. User uploads CSV via frontend → Flask `/upload` endpoint reads columns with pandas
2. User selects plot type and columns → Frontend sends JSON to `/plot` endpoint
3. Backend generates matplotlib plot, saves as UUID-named PNG in `static/plots/`
4. Frontend displays plot image via returned URL path

## Development Workflow

**Running the Application:**
```bash
cd backend
python app.py  # Runs on localhost:5000 with debug=True
```
Open `frontend/index.html` in browser (serves static files, makes API calls to localhost:5000)

**Dependencies:**
- Flask, pandas, matplotlib, numpy (see `backend/uploads/static/plots/requirements.txt`)

## Code Patterns

**Backend API Design:**
- REST endpoints return JSON with consistent error handling
- File uploads use Flask's `request.files`, saved to `uploads/` folder
- Plot generation uses matplotlib with `plt.savefig()` and `plt.close()` cleanup
- Plot filenames: UUID-based for uniqueness (`f"{uuid.uuid4()}.png"`)

**Frontend Interaction:**
- Vanilla JavaScript with `fetch()` API for HTTP requests
- Dynamic column selection based on uploaded CSV headers
- Conditional UI: scatter plots show two column selectors, others show one

**File Organization:**
- Backend handles both API logic and static file serving
- No database - files stored temporarily in `uploads/`, plots in `static/plots/`
- Sample data: `backend/uploads/mtcars.csv` for testing

**Plot Types Supported:**
- Histogram: single column, uses `df[col].hist(bins=20)`
- Boxplot: single column, uses `df.boxplot(column=col)`
- Scatter: two columns, uses `plt.scatter(df[x], df[y])`

## Key Conventions
- All routes return JSON responses (success data or error messages)
- Matplotlib plots include grid (`plt.grid(True)`) and titles
- Frontend assumes backend runs on localhost:5000
- No authentication or validation beyond basic file existence checks</content>
<parameter name="filePath">d:\csv-visualizer-web\.github\copilot-instructions.md