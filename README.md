# Education-Assistant

Education-Assistant is a GPT-4o powered chatbot designed to assist with queries related to educational opportunities, universities, scholarships, and more.

## Features

- Provides information on universities, courses, and scholarship opportunities.
- Answers general questions related to education.
- Offers personalized advice based on user queries.

## Technology Stack

- **Python 3.10.11**
- **Langchain 0.2.8**
- **Streamlit 1.36.0**
- **Tiktoken**

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

Ensure you have Python (3.10.11 or newer) installed on your machine.

### Installation

1. Clone the repository:
    ```sh
    git clone https://github.com/yourusername/education-assistant.git
    cd education-assistant
    ```

2. Install the required Python packages:
    ```sh
    pip install -r requirements.txt
    ```

3. Set your OpenAI API Key and Tavily API Key as Environment Variables in a `.env` file:
    ```sh
    echo "OPENAI_API_KEY=your_openai_api_key" > .env
    echo "TAVILY_API_KEY=your_tavily_api_key" >> .env
    ```

4. Run the application:
    ```sh
    python main.py
    ```

### Usage

Open your browser and navigate to `http://localhost:8501` to interact with the Education-Assistant chatbot.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request with your improvements.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contact

For any questions or inquiries, please contact [yourname](mailto:youremail@example.com).
