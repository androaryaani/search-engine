# 🔍 Google Search Engine

A modern, user-friendly web search interface built with Streamlit and powered by SerpAPI. This application provides a clean white interface with black text for optimal readability and professional appearance.

## ✨ Features

- **🔍 Google Search Integration**: Real-time Google search results using SerpAPI
- **🎨 Clean White UI**: Professional white background with black text and borders
- **📱 Multi-Page Navigation**: Home, Search, Settings, and About pages
- **⚙️ Customizable Search Options**: 
  - Number of results (5-20)
  - Safe search settings
  - Country-specific results
- **🔐 Secure Configuration**: API keys managed through environment variables
- **📊 User-Friendly Interface**: Responsive design with proper contrast

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- SerpAPI account and API key

### Installation

1. **Clone or download the project files**
   ```bash
   git clone <repository-url>
   cd google-search-engine
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Key**
   - Create a `.env` file in the project root
   - Add your SerpAPI key:
   ```env
   SERP_API_KEY=your_serpapi_key_here
   APP_TITLE=Google Search Engine
   APP_DESCRIPTION=Search the web with Google using SerpAPI
   ```

4. **Run the application**
   ```bash
   streamlit run google-search.py
   ```

5. **Open in browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in the terminal

## 📁 Project Structure

```
google-search-engine/
├── google-search.py      # Main application file
├── .env                  # Environment variables (API keys)
├── requirements.txt      # Python dependencies
└── README.md            # Project documentation
```

## 🛠️ Configuration

### Environment Variables

The application uses environment variables for secure configuration:

| Variable | Description | Required |
|----------|-------------|----------|
| `SERP_API_KEY` | Your SerpAPI key | Yes |
| `APP_TITLE` | Application title | No |
| `APP_DESCRIPTION` | Application description | No |

### Getting SerpAPI Key

1. Visit [SerpAPI](https://serpapi.com/)
2. Sign up for a free account
3. Get your API key from the dashboard
4. Add it to your `.env` file

## 🎯 Usage

### Navigation

- **🏠 Home**: Welcome page with feature overview
- **🔍 Search**: Main search functionality
- **⚙️ Settings**: API configuration and theme info
- **ℹ️ About**: Project information and technologies used

### Search Options

- **Number of Results**: Choose between 5-20 results per search
- **Safe Search**: Off, Moderate, or Strict filtering
- **Country**: Select country for localized results (US, India, UK, Canada, Australia)

### Search Features

- Real-time Google search results
- Clickable result titles that open in new tabs
- Clean result cards with title, URL, and description
- Error handling for API issues
- Loading indicators during search

## 🎨 Design Features

- **White Background**: Clean, professional appearance
- **Black Text & Borders**: High contrast for readability
- **Responsive Layout**: Works on different screen sizes
- **User-Friendly Navigation**: Intuitive sidebar navigation
- **Search Result Cards**: Organized, easy-to-read result display

## 🔧 Technical Details

### Dependencies

- **Streamlit**: Web application framework
- **google-search-results**: SerpAPI Python client
- **python-dotenv**: Environment variable management

### Key Components

1. **Multi-page Navigation**: Streamlit selectbox-based page routing
2. **Custom CSS**: Comprehensive styling for white theme
3. **API Integration**: SerpAPI for Google search results
4. **Environment Configuration**: Secure API key management
5. **Error Handling**: Graceful handling of API errors and edge cases

## 🚨 Troubleshooting

### Common Issues

1. **API Key Not Found**
   - Ensure `.env` file exists in project root
   - Check that `SERP_API_KEY` is correctly set
   - Verify no extra spaces or quotes around the key

2. **No Search Results**
   - Check your SerpAPI account quota
   - Verify internet connection
   - Try different search terms

3. **Styling Issues**
   - Refresh the browser page
   - Clear browser cache
   - Ensure you're using a modern browser

### Error Messages

- `❌ SerpAPI key not found!`: Check your `.env` file
- `⚠️ No results found`: Try different search terms or check API quota
- `❌ Error occurred`: Check internet connection and API key validity

## 📝 Development

### Adding New Features

1. **New Pages**: Add to the page selectbox and create corresponding content
2. **Search Filters**: Extend the sidebar options and update API parameters
3. **Styling**: Modify the CSS section in the main file

### Customization

- **Colors**: Update CSS color values in the style section
- **Layout**: Modify Streamlit columns and containers
- **API Parameters**: Add new SerpAPI parameters in the search function

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Streamlit**: For the amazing web app framework
- **SerpAPI**: For providing Google search API access
- **Python Community**: For the excellent libraries and tools

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Verify your API key and configuration
3. Ensure all dependencies are installed correctly
4. Check the terminal output for error messages

---

**Built with ❤️ using Python and Streamlit**

*Last updated: August 2025*