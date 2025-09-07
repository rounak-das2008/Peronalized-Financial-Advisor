Create a high-level system architecture flowchart for a Personalized Financial Advisor platform. The diagram should show:

**Main Components:**
1. **User Interface Layer**: Streamlit web application with two dashboards (Customer Dashboard and Admin Dashboard)
2. **Authentication System**: Role-based login (Admin/Customer) with session management
3. **Data Layer**: CSV file storage for customer transactions and reference data
4. **Analytics Engine**: Spending analysis, RFM metrics, cash flow prediction, and insights generation
5. **Machine Learning Services**: Customer segmentation using K-means clustering and PCA visualization
6. **Recommendation System**: Product recommendations based on spending patterns and customer segments
7. **AI Chatbot**: Google Vertex AI integration with Gemini 2.5 Flash model for financial assistance
8. **Google Cloud Services**: Vertex AI platform, Google Auth, and Google Cloud AI Platform

**Data Flow:**
- Users login through Streamlit interface
- System loads customer data from CSV files
- Analytics engine processes spending data and generates insights
- ML clustering creates customer segments
- Recommendation system generates personalized product suggestions
- AI chatbot provides financial advice using Vertex AI
- Results displayed through role-appropriate dashboards

**Key Services Integration:**
- Google Cloud Project with Vertex AI API
- Google Authentication (Service Account/ADC)
- Gemini 2.5 Flash model for conversational AI
- Streamlit for web interface
- Scikit-learn for ML clustering
- Plotly for data visualization

**User Types:**
- Customers: View personal analytics, insights, and recommendations
- Admins: Access aggregated analytics and customer segments

Make it clean, professional, and suitable for showcasing to an audience. Use appropriate icons and color coding for different service types (Google Cloud services in blue, data processing in green, user interfaces in purple, etc.). Keep it simple but comprehensive enough to show the complete system architecture and data flow.