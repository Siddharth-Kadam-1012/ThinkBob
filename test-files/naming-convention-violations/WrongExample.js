// ❌ WRONG: This file violates multiple naming conventions

// File name: WrongExample.js (should be wrong-example.js) ✗

// Constants NOT using SCREAMING_SNAKE_CASE ✗
const api_key = 'your-api-key-here';  // Should be API_KEY
const maxRetryCount = 3;              // Should be MAX_RETRY_COUNT
const default_timeout = 5000;         // Should be DEFAULT_TIMEOUT
const BaseUrl = 'https://api.example.com';  // Should be BASE_URL

// Variables using wrong cases ✗
const UserName = 'John Doe';          // Should be userName (camelCase)
const is_authenticated = true;        // Should be isAuthenticated (camelCase)

// Functions NOT using camelCase ✗
function GetUserData(user_id) {       // Should be getUserData
  return fetch(`${BaseUrl}/users/${user_id}`);
}

function Calculate_Total(items) {     // Should be calculateTotal
  return items.reduce((sum, item) => sum + item.price, 0);
}

// Classes NOT using PascalCase ✗
class user_service {                  // Should be UserService
  constructor(apiKey) {
    this.apiKey = apiKey;
  }

  async FetchUser(id) {               // Method should be fetchUser (camelCase)
    const response = await fetch(`${BaseUrl}/users/${id}`);
    return response.json();
  }
}

// Classes with wrong naming ✗
class dataRepository {                // Should be DataRepository
  constructor() {
    this.data = [];
  }

  Add_Item(item) {                    // Method should be addItem (camelCase)
    this.data.push(item);
  }
}

module.exports = {
  api_key,
  maxRetryCount,
  GetUserData,
  user_service,
  dataRepository
};

// Made with Bob
