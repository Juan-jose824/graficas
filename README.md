# Web API Visualization Project

This project is a web application that connects to a MongoDB database and provides various data visualizations using different libraries such as Plotly, Plotnine, Bokeh, and Altair.

## Project Structure

```
web-api-visualization
├── src
│   ├── main.py               # Entry point of the application
│   ├── api
│   │   └── routes.py         # API routes definition
│   ├── db
│   │   └── mongodb.py        # MongoDB connection management
│   ├── visualizations
│   │   ├── plotly_vis.py     # Plotly visualizations
│   │   ├── plotnine_vis.py    # Plotnine visualizations
│   │   ├── bokeh_vis.py      # Bokeh visualizations
│   │   └── altair_vis.py     # Altair visualizations
│   └── utils
│       └── helpers.py        # Utility functions for data processing
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd web-api-visualization
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Set up your MongoDB connection URI in the `src/db/mongodb.py` file.

## Usage

To run the web application, execute the following command:

```
python src/main.py
```

Once the server is running, you can access the API endpoints defined in `src/api/routes.py` to retrieve data and generate visualizations.

## Examples

- To generate a Plotly bar chart, send a request to the corresponding API endpoint.
- Similarly, you can use the endpoints for Plotnine, Bokeh, and Altair visualizations.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.