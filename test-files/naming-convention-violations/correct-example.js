// ✅ CORRECT: This file follows all naming conventions

// File name: correct-example.js (kebab-case) ✓

// Constants use SCREAMING_SNAKE_CASE ✓
const API_KEY = 'your-api-key-here';
const MAX_RETRY_COUNT = 3;
const DEFAULT_TIMEOUT = 5000;
const BASE_URL = 'https://api.example.com';

// Variables and functions use camelCase ✓
const userName = 'John Doe';
const isAuthenticated = true;

function getUserData(userId) {
  return fetch(`${BASE_URL}/users/${userId}`);
}

function calculateTotal(items) {
  return items.reduce((sum, item) => sum + item.price, 0);
}

// Classes use PascalCase ✓
class UserService {
  constructor(apiKey) {
    this.apiKey = apiKey;
  }

  async fetchUser(id) {
    const response = await fetch(`${BASE_URL}/users/${id}`);
    return response.json();
  }
}

// Interfaces/Types use PascalCase ✓
class DataRepository {
  constructor() {
    this.data = [];
  }

  add(item) {
    this.data.push(item);
  }
}

module.exports = {
  API_KEY,
  MAX_RETRY_COUNT,
  getUserData,
  UserService,
  DataRepository
};

// Made with Bob
