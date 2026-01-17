import streamlit as st
from groq import Groq
import json
from datetime import datetime
import pandas as pd
import io

st.set_page_config(
    page_title="Smart AI Budget",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("💰 Smart AI Budget Assistant")
st.markdown("Get AI-powered financial advice and budget recommendations")

def call_groq_api(prompt, api_key, model="llama-3.3-70b-versatile"):
    """Call Groq API for financial advice"""
    try:
        client = Groq(api_key=api_key)
        
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful financial advisor assistant. Provide practical, actionable budget advice and financial guidance. Be concise and specific."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_tokens=1000,
            temperature=0.3
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"Error calling Groq API: {str(e)}"

def main():
    # Sidebar for API configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        api_key = st.text_input(
            "Groq API Key",
            type="password",
            help="Enter your Groq API key from groq.com",
            value=st.session_state.get("api_key", "")
        )
        
        if api_key:
            st.session_state.api_key = api_key
        
        st.markdown("---")
        st.markdown("### 📝 How to use:")
        st.markdown("1. Enter your Groq API key")
        st.markdown("2. Select a financial service")
        st.markdown("3. Provide your financial information")
        st.markdown("4. Get AI-powered advice")
        
        st.markdown("---")
        st.markdown("### 🔑 Get API Key:")
        st.markdown("Visit [groq.com](https://groq.com) to get your API key")
    
    # Main content area
    st.header("📊 Financial Services")
    
    # Service selection
    service = st.selectbox(
        "Select Financial Service",
        ["Budget Analysis", "Savings Goal", "Expense Tracking", "Investment Advice", "Debt Management", "File Upload Analysis"],
        index=0,
        help="Choose the financial service you need"
    )
    
    if service == "Budget Analysis":
        st.subheader("📈 Budget Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            monthly_income = st.number_input("Monthly Income ($)", min_value=0, value=3000)
            housing = st.number_input("Housing Cost ($)", min_value=0, value=1000)
            food = st.number_input("Food & Groceries ($)", min_value=0, value=400)
            transportation = st.number_input("Transportation ($)", min_value=0, value=200)
        
        with col2:
            utilities = st.number_input("Utilities ($)", min_value=0, value=150)
            entertainment = st.number_input("Entertainment ($)", min_value=0, value=100)
            other_expenses = st.number_input("Other Expenses ($)", min_value=0, value=150)
        
        if st.button("🔍 Analyze Budget", type="primary", use_container_width=True):
            api_key = st.session_state.get("api_key")
            if not api_key:
                st.error("Please enter your Groq API key in the sidebar")
            else:
                total_expenses = housing + food + transportation + utilities + entertainment + other_expenses
                remaining = monthly_income - total_expenses
                
                prompt = f"""
                Analyze this monthly budget:
                Income: ${monthly_income}
                Housing: ${housing}
                Food: ${food}
                Transportation: ${transportation}
                Utilities: ${utilities}
                Entertainment: ${entertainment}
                Other: ${other_expenses}
                Total Expenses: ${total_expenses}
                Remaining: ${remaining}
                
                Provide specific advice on:
                1. Budget health assessment
                2. Areas for potential savings
                3. Recommendations for improvement
                """
                
                with st.spinner("🤖 AI is analyzing your budget..."):
                    advice = call_groq_api(prompt, api_key)
                
                st.subheader("📋 AI Budget Analysis")
                st.write(advice)
    
    elif service == "Savings Goal":
        st.subheader("🎯 Savings Goal Planner")
        
        goal_type = st.selectbox("Savings Goal Type", ["Emergency Fund", "Vacation", "New Car", "House Down Payment", "Retirement", "Other"])
        target_amount = st.number_input("Target Amount ($)", min_value=0, value=10000)
        monthly_contribution = st.number_input("Monthly Contribution ($)", min_value=0, value=500)
        timeframe_months = st.number_input("Timeframe (months)", min_value=1, value=24)
        
        if st.button("📊 Plan Savings", type="primary", use_container_width=True):
            api_key = st.session_state.get("api_key")
            if not api_key:
                st.error("Please enter your Groq API key in the sidebar")
            else:
                total_saved = monthly_contribution * timeframe_months
                progress = (total_saved / target_amount) * 100 if target_amount > 0 else 0
                
                prompt = f"""
                Create a savings plan for this goal:
                Goal Type: {goal_type}
                Target Amount: ${target_amount}
                Monthly Contribution: ${monthly_contribution}
                Timeframe: {timeframe_months} months
                Total Saved: ${total_saved}
                Progress: {progress:.1f}%
                
                Provide advice on:
                1. Feasibility of the goal
                2. Strategies to reach the goal faster
                3. Tips for staying on track
                """
                
                with st.spinner("🤖 AI is creating your savings plan..."):
                    advice = call_groq_api(prompt, api_key)
                
                st.subheader("📋 AI Savings Plan")
                st.write(advice)
    
    elif service == "Expense Tracking":
        st.subheader("📝 Expense Tracker")
        
        expense_category = st.selectbox("Expense Category", ["Food", "Transportation", "Entertainment", "Shopping", "Bills", "Healthcare", "Other"])
        expense_amount = st.number_input("Expense Amount ($)", min_value=0, value=50)
        expense_description = st.text_input("Description", placeholder="What was this expense for?")
        
        if st.button("➕ Add Expense", type="primary", use_container_width=True):
            if expense_description:
                # Store expense in session state
                if 'expenses' not in st.session_state:
                    st.session_state.expenses = []
                
                expense = {
                    'category': expense_category,
                    'amount': expense_amount,
                    'description': expense_description,
                    'date': datetime.now().strftime("%Y-%m-%d")
                }
                
                st.session_state.expenses.append(expense)
                st.success("Expense added successfully!")
            else:
                st.error("Please enter a description for the expense")
        
        # Display expenses
        if 'expenses' in st.session_state and st.session_state.expenses:
            st.subheader("📊 Recent Expenses")
            
            total_spent = sum(exp['amount'] for exp in st.session_state.expenses)
            st.metric("Total Spent", f"${total_spent:.2f}")
            
            for expense in st.session_state.expenses[-5:]:  # Show last 5 expenses
                st.write(f"**{expense['date']}** - {expense['category']}: ${expense['amount']:.2f} - {expense['description']}")
            
            if st.button("🤖 Get Expense Analysis", type="secondary"):
                api_key = st.session_state.get("api_key")
                if api_key:
                    expenses_text = "\n".join([f"{exp['category']}: ${exp['amount']} - {exp['description']}" for exp in st.session_state.expenses])
                    
                    prompt = f"""
                    Analyze these recent expenses:
                    {expenses_text}
                    Total: ${total_spent}
                    
                    Provide insights on:
                    1. Spending patterns
                    2. Areas where money can be saved
                    3. Budget recommendations
                    """
                    
                    with st.spinner("🤖 AI is analyzing your expenses..."):
                        advice = call_groq_api(prompt, api_key)
                    
                    st.subheader("📋 AI Expense Analysis")
                    st.write(advice)
    
    elif service == "Investment Advice":
        st.subheader("💼 Investment Advice")
        
        risk_tolerance = st.selectbox("Risk Tolerance", ["Conservative", "Moderate", "Aggressive"])
        investment_amount = st.number_input("Investment Amount ($)", min_value=0, value=5000)
        investment_goal = st.selectbox("Investment Goal", ["Retirement", "Wealth Building", "Education Fund", "House Purchase", "Other"])
        time_horizon = st.selectbox("Time Horizon", ["Short-term (1-2 years)", "Medium-term (3-5 years)", "Long-term (5+ years)"])
        
        if st.button("🎯 Get Investment Advice", type="primary", use_container_width=True):
            api_key = st.session_state.get("api_key")
            if not api_key:
                st.error("Please enter your Groq API key in the sidebar")
            else:
                prompt = f"""
                Provide investment advice for this profile:
                Risk Tolerance: {risk_tolerance}
                Investment Amount: ${investment_amount}
                Investment Goal: {investment_goal}
                Time Horizon: {time_horizon}
                
                Provide recommendations on:
                1. Suitable investment types
                2. Portfolio allocation suggestions
                3. Risk management strategies
                """
                
                with st.spinner("🤖 AI is generating investment advice..."):
                    advice = call_groq_api(prompt, api_key)
                
                st.subheader("📋 AI Investment Advice")
                st.write(advice)
    
    elif service == "Debt Management":
        st.subheader("🔗 Debt Management")
        
        col1, col2 = st.columns(2)
        
        with col1:
            total_debt = st.number_input("Total Debt Amount ($)", min_value=0, value=10000)
            interest_rate = st.number_input("Average Interest Rate (%)", min_value=0.0, max_value=30.0, value=15.0, step=0.1)
        
        with col2:
            monthly_payment = st.number_input("Current Monthly Payment ($)", min_value=0, value=300)
            debt_type = st.selectbox("Debt Type", ["Credit Card", "Student Loan", "Personal Loan", "Mortgage", "Car Loan", "Other"])
        
        if st.button("📊 Get Debt Strategy", type="primary", use_container_width=True):
            api_key = st.session_state.get("api_key")
            if not api_key:
                st.error("Please enter your Groq API key in the sidebar")
            else:
                months_to_payoff = total_debt / monthly_payment if monthly_payment > 0 else 0
                total_interest = (total_debt * (interest_rate/100) * (months_to_payoff/12)) if months_to_payoff > 0 else 0
                
                prompt = f"""
                Create a debt management strategy for this situation:
                Total Debt: ${total_debt}
                Interest Rate: {interest_rate}%
                Monthly Payment: ${monthly_payment}
                Debt Type: {debt_type}
                Estimated Time to Payoff: {months_to_payoff:.1f} months
                Estimated Total Interest: ${total_interest:.2f}
                
                Provide advice on:
                1. Payoff strategies (avalanche vs snowball)
                2. Ways to reduce interest costs
                3. Tips to accelerate debt repayment
                """
                
                with st.spinner("🤖 AI is creating your debt strategy..."):
                    advice = call_groq_api(prompt, api_key)
                
                st.subheader("📋 AI Debt Strategy")
                st.write(advice)
    
    elif service == "File Upload Analysis":
        st.subheader("📁 Upload Financial Data")
        
        st.markdown("""
        **Upload your financial data files for AI analysis:**
        - CSV files with transaction data
        - Excel files (.xlsx) with budget information
        - Files should contain columns like: date, description, amount, category
        """)
        
        uploaded_file = st.file_uploader(
            "Choose a financial file",
            type=['csv', 'xlsx'],
            help="Upload your financial data file (CSV or Excel)"
        )
        
        if uploaded_file is not None:
            try:
                # Read the file based on its type
                if uploaded_file.name.endswith('.csv'):
                    df = pd.read_csv(uploaded_file)
                else:  # Excel file
                    df = pd.read_excel(uploaded_file)
                
                st.success(f"✅ File '{uploaded_file.name}' uploaded successfully!")
                
                # Display data preview
                st.subheader("📊 Data Preview")
                st.dataframe(df.head(10))
                
                # Show basic statistics
                st.subheader("📈 Data Summary")
                st.write(f"**Total Records:** {len(df)}")
                st.write(f"**Columns:** {', '.join(df.columns)}")
                
                # Try to find amount column
                amount_columns = [col for col in df.columns if any(keyword in col.lower() for keyword in ['amount', 'price', 'cost', 'value', 'total'])]
                
                if amount_columns:
                    amount_col = amount_columns[0]
                    try:
                        total_amount = df[amount_col].sum()
                        st.write(f"**Total Amount:** ${total_amount:,.2f}")
                    except:
                        st.write("**Total Amount:** Could not calculate (non-numeric data)")
                
                # Analysis options
                st.subheader("🔍 Analysis Options")
                
                analysis_type = st.selectbox(
                    "Select Analysis Type",
                    ["Spending Analysis", "Income Analysis", "Category Breakdown", "Trend Analysis", "Custom Analysis"]
                )
                
                if st.button("🤖 Analyze Data", type="primary", use_container_width=True):
                    api_key = st.session_state.get("api_key")
                    if not api_key:
                        st.error("Please enter your Groq API key in the sidebar")
                    else:
                        # Prepare data summary for AI
                        data_summary = f"""
                        Analyze this financial dataset:
                        File: {uploaded_file.name}
                        Total Records: {len(df)}
                        Columns: {', '.join(df.columns)}
                        
                        Sample data:
                        {df.head(5).to_string()}
                        
                        Analysis requested: {analysis_type}
                        
                        Provide insights on:
                        1. Key patterns and trends
                        2. Areas of concern or opportunity
                        3. Specific recommendations based on the data
                        4. Any anomalies or unusual patterns
                        """
                        
                        with st.spinner("🤖 AI is analyzing your financial data..."):
                            advice = call_groq_api(data_summary, api_key)
                        
                        st.subheader("📋 AI Analysis Results")
                        st.write(advice)
                        
                        # Download analysis button
                        st.download_button(
                            label="📥 Download Analysis",
                            data=advice,
                            file_name=f"financial_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            mime="text/plain"
                        )
                
            except Exception as e:
                st.error(f"❌ Error reading file: {str(e)}")
                st.markdown("""
                **Common file format issues:**
                - Ensure your CSV has proper headers
                - Check that date columns are in a consistent format
                - Make sure amount columns contain numeric values
                - Remove any special characters from column names
                """)
        
        else:
            st.info("👈 Upload a file to get started with AI analysis")

if __name__ == "__main__":
    main()
