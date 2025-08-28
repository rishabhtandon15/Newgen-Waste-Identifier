import streamlit as st
import pandas as pd
from typing import Dict, List, Tuple
import time
import random
from passlib.hash import sha256_crypt

class WasteDatabase:
    """
    A class to manage waste items using hash maps and dictionaries.
    Provides fast lookup and categorization of waste items.
    """
    
    def __init__(self):
        # Hash map for waste items with their categories and disposal instructions
        self.waste_items = {
            # Plastic items
            "plastic bottle": {"category": "Plastic", "disposal": "Rinse and place in recycling bin", "color": "#FF6B6B"},
            "plastic bag": {"category": "Plastic", "disposal": "Take to grocery store collection bin", "color": "#FF6B6B"},
            "yogurt container": {"category": "Plastic", "disposal": "Clean and recycle", "color": "#FF6B6B"},
            "plastic straw": {"category": "Plastic", "disposal": "Avoid single-use, switch to reusable", "color": "#FF6B6B"},
            "plastic cup": {"category": "Plastic", "disposal": "Clean and recycle if marked recyclable", "color": "#FF6B6B"},
            
            # Organic waste
            "apple core": {"category": "Organic", "disposal": "Compost bin or organic waste", "color": "#4ECDC4"},
            "banana peel": {"category": "Organic", "disposal": "Compost bin or organic waste", "color": "#4ECDC4"},
            "vegetable scraps": {"category": "Organic", "disposal": "Compost bin or organic waste", "color": "#4ECDC4"},
            "coffee grounds": {"category": "Organic", "disposal": "Compost bin - excellent for soil", "color": "#4ECDC4"},
            "eggshells": {"category": "Organic", "disposal": "Crush and add to compost", "color": "#4ECDC4"},
            
            # Metal items
            "aluminum can": {"category": "Metal", "disposal": "Rinse and recycle - high value!", "color": "#FFE66D"},
            "tin can": {"category": "Metal", "disposal": "Remove label, rinse, and recycle", "color": "#FFE66D"},
            "metal bottle cap": {"category": "Metal", "disposal": "Collect in container and recycle", "color": "#FFE66D"},
            "steel wire": {"category": "Metal", "disposal": "Take to scrap metal facility", "color": "#FFE66D"},
            "copper wire": {"category": "Metal", "disposal": "Valuable - take to scrap metal dealer", "color": "#FFE66D"},
            
            # Paper items
            "newspaper": {"category": "Paper", "disposal": "Clean and dry - recycle", "color": "#A8E6CF"},
            "cardboard box": {"category": "Paper", "disposal": "Flatten and recycle", "color": "#A8E6CF"},
            "office paper": {"category": "Paper", "disposal": "Shred if sensitive, then recycle", "color": "#A8E6CF"},
            "paper cup": {"category": "Paper", "disposal": "Check if wax-coated before recycling", "color": "#A8E6CF"},
            "magazine": {"category": "Paper", "disposal": "Remove plastic wrap, then recycle", "color": "#A8E6CF"},
            
            # E-Waste items
            "old phone": {"category": "E-Waste", "disposal": "Take to certified e-waste facility", "color": "#DDA0DD"},
            "laptop": {"category": "E-Waste", "disposal": "Wipe data, take to e-waste center", "color": "#DDA0DD"},
            "battery": {"category": "E-Waste", "disposal": "Special battery collection point", "color": "#DDA0DD"},
            "charger": {"category": "E-Waste", "disposal": "E-waste facility or electronics store", "color": "#DDA0DD"},
            "led bulb": {"category": "E-Waste", "disposal": "Special collection - contains electronics", "color": "#DDA0DD"},
        }
        
        # Category-based hash map for quick filtering
        self.categories = {
            "Plastic": [item for item, data in self.waste_items.items() if data["category"] == "Plastic"],
            "Organic": [item for item, data in self.waste_items.items() if data["category"] == "Organic"],
            "Metal": [item for item, data in self.waste_items.items() if data["category"] == "Metal"],
            "Paper": [item for item, data in self.waste_items.items() if data["category"] == "Paper"],
            "E-Waste": [item for item, data in self.waste_items.items() if data["category"] == "E-Waste"],
        }
    
    def lookup_item(self, item_name: str) -> Dict:
        """
        Fast O(1) lookup using hash map
        Returns waste item information or None if not found
        """
        return self.waste_items.get(item_name.lower(), None)
    
    def fuzzy_search(self, query: str) -> List[Tuple[str, float]]:
        """
        Fuzzy search implementation for partial matches
        Returns list of (item_name, similarity_score) tuples
        """
        query = query.lower().strip()
        matches = []
        
        for item_name in self.waste_items.keys():
            # Simple similarity calculation based on substring matching
            if query in item_name:
                similarity = len(query) / len(item_name)
                matches.append((item_name, similarity))
            elif any(word in item_name for word in query.split()):
                similarity = 0.5  # Partial word match
                matches.append((item_name, similarity))
        
        return matches
    
    def get_category_items(self, category: str) -> List[str]:
        """
        Get all items in a specific category using hash map lookup
        """
        return self.categories.get(category, [])

class SortingAlgorithms:
    """
    Implementation of sorting algorithms for organizing waste data
    """
    
    @staticmethod
    def quick_sort(arr: List[Tuple], key_func=lambda x: x[0]) -> List[Tuple]:
        """
        Quick sort implementation for sorting waste items
        Time complexity: O(n log n) average case
        """
        if len(arr) <= 1:
            return arr
        
        pivot = key_func(arr[len(arr) // 2])
        left = [x for x in arr if key_func(x) < pivot]
        middle = [x for x in arr if key_func(x) == pivot]
        right = [x for x in arr if key_func(x) > pivot]
        
        return (SortingAlgorithms.quick_sort(left, key_func) + 
                middle + 
                SortingAlgorithms.quick_sort(right, key_func))
    
    @staticmethod
    def merge_sort(arr: List[Tuple], key_func=lambda x: x[0]) -> List[Tuple]:
        """
        Merge sort implementation for stable sorting
        Time complexity: O(n log n) worst case
        """
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = SortingAlgorithms.merge_sort(arr[:mid], key_func)
        right = SortingAlgorithms.merge_sort(arr[mid:], key_func)
        
        return SortingAlgorithms._merge(left, right, key_func)
    
    @staticmethod
    def _merge(left: List[Tuple], right: List[Tuple], key_func) -> List[Tuple]:
        """Helper function for merge sort"""
        result = []
        i, j = 0, 0
        
        while i < len(left) and j < len(right):
            if key_func(left[i]) <= key_func(right[j]):
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result

class AuthenticationManager:
    def __init__(self):
        # In a real app, this should be a persistent database, not in-memory
        if "users" not in st.session_state:
            st.session_state.users = {}
        if "logged_in" not in st.session_state:
            st.session_state.logged_in = False
        if "username" not in st.session_state:
            st.session_state.username = ""

    def login(self, username, password):
        if username in st.session_state.users and \
           sha256_crypt.verify(password, st.session_state.users[username]):
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success(f"Welcome back, {username}!")
            st.rerun()
            return True
        else:
            st.error("Invalid username or password")
            return False

    def signup(self, username, password):
        if username in st.session_state.users:
            st.warning("Username already exists. Please choose a different one.")
            return False
        else:
            hashed_password = sha256_crypt.encrypt(password)
            st.session_state.users[username] = hashed_password
            st.success("Sign-up successful! Please log in.")
            return True

    def logout(self):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.info("You have been logged out.")
        st.rerun()

    def render_auth_ui(self):
        st.markdown("### 🔒 Login or Sign Up")
        login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

        with login_tab:
            with st.form("login_form"):
                username = st.text_input("Username", key="login_user")
                password = st.text_input("Password", type="password", key="login_pass")
                login_button = st.form_submit_button("Login")
                if login_button:
                    self.login(username, password)

        with signup_tab:
            with st.form("signup_form"):
                username = st.text_input("Choose a Username", key="signup_user")
                password = st.text_input("Create a Password", type="password", key="signup_pass")
                signup_button = st.form_submit_button("Sign Up")
                if signup_button:
                    self.signup(username, password)

class WasteIdentifierApp:
    """
    Main application class that orchestrates the Streamlit interface
    """
    
    def __init__(self):
        self.waste_db = WasteDatabase()
        self.sorter = SortingAlgorithms()
        self.auth_manager = AuthenticationManager()
        
    def setup_page_config(self):
        """Configure Streamlit page settings"""
        st.set_page_config(
            page_title="Newgen- Waste Identifier",
            page_icon="♻️",
            layout="wide",
            initial_sidebar_state="expanded"
        )
    
    def render_header(self):
        """Render application header with styling"""
        st.markdown("""
        <div style="text-align: center; padding: 1rem;">
            <h1 style="color: #2E8B57; font-size: 3rem;">♻️ Newgen- Waste Identifier</h1>
            <p style="font-size: 1.2rem; color: #666;">
                Identify waste items and learn proper disposal methods
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    def render_search_interface(self):
        """Render the main search interface"""
        st.markdown("### 🔍 Search for Waste Items")
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            search_query = st.text_input(
                "Enter waste item name:",
                placeholder="e.g., plastic bottle, banana peel, aluminum can",
                help="Type the name of the waste item you want to identify"
            )
        
        with col2:
            search_button = st.button("🔍 Search", type="primary")
        
        return search_query, search_button
    
    def display_item_result(self, item_name: str, item_data: Dict):
        """Display individual item result with styling"""
        category_color = item_data["color"]
        
        st.markdown(f"""
        <div style="
            border-left: 5px solid {category_color};
            padding: 1rem;
            margin: 1rem 0;
            background-color: #f8f9fa;
            border-radius: 0 10px 10px 0;
        ">
            <h3 style="color: {category_color}; margin: 0;">
                {item_name.title()}
            </h3>
            <p style="margin: 0.5rem 0;"><strong>Category:</strong> {item_data['category']}</p>
            <p style="margin: 0;"><strong>Disposal Instructions:</strong> {item_data['disposal']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    def handle_search_results(self, query: str):
        """Process and display search results"""
        if not query.strip():
            st.warning("Please enter a waste item to search.")
            return
        
        # Direct lookup first (O(1) hash map lookup)
        direct_match = self.waste_db.lookup_item(query)
        
        if direct_match:
            st.success("✅ Exact match found!")
            self.display_item_result(query, direct_match)
        else:
            # Fuzzy search for partial matches
            fuzzy_matches = self.waste_db.fuzzy_search(query)
            
            if fuzzy_matches:
                st.info("🔍 Similar items found:")
                
                # Sort matches by similarity using quick sort
                sorted_matches = self.sorter.quick_sort(
                    fuzzy_matches, 
                    key_func=lambda x: -x[1]  # Sort by similarity descending
                )
                
                # Display top 5 matches
                for item_name, similarity in sorted_matches[:5]:
                    item_data = self.waste_db.lookup_item(item_name)
                    if item_data:
                        self.display_item_result(item_name, item_data)
            else:
                st.error("❌ No matching items found. Try different keywords.")
                self.suggest_alternatives()
    
    def suggest_alternatives(self):
        """Suggest alternative search terms"""
        st.markdown("### 💡 Try searching for:")
        
        # Get random suggestions from each category
        suggestions = []
        for category, items in self.waste_db.categories.items():
            if items:
                suggestions.append(random.choice(items))
        
        cols = st.columns(len(suggestions))
        for i, suggestion in enumerate(suggestions):
            with cols[i]:
                if st.button(f"🔍 {suggestion.title()}", key=f"suggest_{i}"):
                    st.session_state['search_query'] = suggestion
                    st.rerun()
    
    def render_category_browser(self):
        """Render category-based browsing interface"""
        st.markdown("### 📂 Browse by Category")
        
        selected_category = st.selectbox(
            "Select a waste category:",
            ["All Categories"] + list(self.waste_db.categories.keys()),
            help="Browse waste items by category"
        )
        
        if selected_category != "All Categories":
            items = self.waste_db.get_category_items(selected_category)
            
            # Sort items alphabetically using merge sort (stable sort)
            item_tuples = [(item, self.waste_db.lookup_item(item)) for item in items]
            sorted_items = self.sorter.merge_sort(item_tuples, key_func=lambda x: x[0])
            
            st.markdown(f"**{len(sorted_items)} items in {selected_category} category:**")
            
            for item_name, item_data in sorted_items:
                with st.expander(f"{item_name.title()} - {item_data['category']}"):
                    st.write(f"**Disposal:** {item_data['disposal']}")
    
    def render_statistics(self):
        """Render application statistics"""
        st.markdown("### 📊 Database Statistics")
        
        total_items = len(self.waste_db.waste_items)
        categories_count = {cat: len(items) for cat, items in self.waste_db.categories.items()}
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Items", total_items)
        
        with col2:
            most_common_category = max(categories_count.items(), key=lambda x: x[1])
            st.metric("Largest Category", f"{most_common_category[0]} ({most_common_category[1]})")
        
        with col3:
            st.metric("Categories", len(self.waste_db.categories))
        
        # Category distribution chart
        if st.checkbox("Show category distribution"):
            df = pd.DataFrame(list(categories_count.items()), columns=['Category', 'Count'])
            st.bar_chart(df.set_index('Category'))
    
    def render_sidebar(self):
        """Render sidebar with additional information"""
        
            

    def run_quiz_mode(self):
        """Run the interactive waste sorting quiz."""
        st.markdown("### 🧠 Sorting Challenge!")
        st.write("Test your knowledge. Select the correct category for the item shown.")

        if 'quiz_item' not in st.session_state:
            self.start_quiz_question()

        if 'quiz_item' in st.session_state:
            item_name = st.session_state.quiz_item
            item_data = self.waste_db.lookup_item(item_name)
            
            correct_category = item_data["category"]
            all_categories = list(self.waste_db.categories.keys())
            
            # Create a list of choices, including the correct one and 3 random incorrect ones
            choices = [correct_category]
            incorrect_choices = [c for c in all_categories if c != correct_category]
            choices.extend(random.sample(incorrect_choices, min(3, len(incorrect_choices))))
            random.shuffle(choices)

            st.markdown(f"**What is the correct category for:** `{item_name.title()}`?")
            user_choice = st.radio("Choose a category:", options=choices, key="quiz_radio")

            if st.button("Check Answer", key="quiz_button"):
                if user_choice == correct_category:
                    st.success("✅ Correct! You've got it right.")
                    st.write(f"**Disposal Tip:** {item_data['disposal']}")
                else:
                    st.error(f"❌ Incorrect. The correct category is **{correct_category}**.")
                    st.write(f"**Disposal Tip:** {item_data['disposal']}")
                
                st.session_state.quiz_result = True
                
            if 'quiz_result' in st.session_state and st.session_state.quiz_result:
                if st.button("Next Question", key="next_quiz_button"):
                    self.start_quiz_question()
                    st.rerun()

    def start_quiz_question(self):
        """Reset the quiz state for a new question."""
        random_item = random.choice(list(self.waste_db.waste_items.keys()))
        st.session_state.quiz_item = random_item
        if 'quiz_result' in st.session_state:
            del st.session_state.quiz_result

    def run_simulation(self):
        """Run the interactive sorting simulation."""
        st.markdown("### 🧪 Virtual Sorting Bin")
        st.write("You will be presented with waste items one by one. Choose the correct bin to dispose of them.")
        
        # Initialize simulation state
        if 'sim_items' not in st.session_state:
            st.session_state.sim_items = random.sample(list(self.waste_db.waste_items.keys()), 5)
            st.session_state.sim_score = 0
            st.session_state.sim_current_index = 0

        total_items = len(st.session_state.sim_items)
        st.metric("Score", st.session_state.sim_score)
        
        if st.session_state.sim_current_index < total_items:
            current_item = st.session_state.sim_items[st.session_state.sim_current_index]
            item_data = self.waste_db.lookup_item(current_item)
            correct_category = item_data["category"]
            
            st.markdown(f"**Item to sort:** `{current_item.title()}`")
            st.markdown(f"Which bin does this belong in?")
            
            bin_cols = st.columns(len(self.waste_db.categories))
            
            for i, category in enumerate(self.waste_db.categories.keys()):
                with bin_cols[i]:
                    if st.button(f"🗑️ {category} Bin", key=f"sim_bin_{i}"):
                        if category == correct_category:
                            st.success("✅ Correct! You placed it in the right bin.")
                            st.session_state.sim_score += 10
                        else:
                            st.error(f"❌ Incorrect. That item belongs in the {correct_category} bin.")
                        
                        st.session_state.sim_current_index += 1
                        time.sleep(1) # Pause for feedback
                        st.rerun()
        else:
            st.balloons()
            st.success(f"Simulation complete! Your final score is **{st.session_state.sim_score} out of {total_items * 10}**.")
            if st.button("Start New Simulation"):
                del st.session_state.sim_items
                st.rerun()

    def run(self):
        """Main application entry point"""
        self.setup_page_config()
        self.render_header()
        
        if st.session_state.logged_in:
            # Main application content
            self.render_sidebar()
            st.sidebar.button("Logout", on_click=self.auth_manager.logout)
            st.sidebar.markdown(f"👋 Logged in as: **{st.session_state.username}**")
            
            tab1, tab2, tab3, tab4, tab5 = st.tabs(
                ["🔍 Search", "📂 Browse", "📊 Statistics", "🧠 Sorting Quiz", "🧪 Simulation"]
            )
            
            with tab1:
                search_query, search_button = self.render_search_interface()
                
                # Handle search from session state (for suggestion buttons)
                if 'search_query' in st.session_state:
                    search_query = st.session_state['search_query']
                    del st.session_state['search_query']
                    search_button = True
                
                if search_button or search_query:
                    self.handle_search_results(search_query)
            
            with tab2:
                self.render_category_browser()
            
            with tab3:
                self.render_statistics()
                
            with tab4:
                self.run_quiz_mode()
                
            with tab5:
                self.run_simulation()
        else:
            # Authentication UI
            self.auth_manager.render_auth_ui()

# Application entry point
def main():
    """Initialize and run the Waste Identifier application"""
    app = WasteIdentifierApp()
    app.run()

if __name__ == "__main__":
    main()