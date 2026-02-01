'use client';

import { useState, useEffect } from 'react';
import { taskApi, userApi, authApi } from '../lib/api';

// Define TypeScript interfaces
interface Task {
  id: number;
  title: string;
  description?: string;
  completed: boolean;
  user_id: string;
  created_at: string;
  updated_at: string;
}

interface User {
  id: string;
  email: string;
  name?: string;
  created_at: string;
}

export default function TodoPage() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [showAuthForm, setShowAuthForm] = useState<'login' | 'register' | null>(null);
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [name, setName] = useState('');

  // Load tasks when component mounts (if logged in)
  useEffect(() => {
    const token = localStorage.getItem('access_token');
    if (token) {
      setIsLoggedIn(true);
      loadTasks();
    }
  }, []);

  const loadTasks = async () => {
    try {
      setLoading(true);
      const tasks = await taskApi.getTasks();
      setTasks(tasks);
      setError('');
    } catch (err) {
      console.error('Error loading tasks:', err);
      setError('Failed to load tasks. Please log in.');
      setIsLoggedIn(false);
      localStorage.removeItem('access_token');
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!title.trim()) {
      setError('Title is required');
      return;
    }

    try {
      setLoading(true);
      await taskApi.createTask({
        title: title.trim(),
        description: description.trim() || undefined
      });

      setTitle('');
      setDescription('');
      await loadTasks(); // Refresh tasks
      setError('');
    } catch (err) {
      console.error('Error creating task:', err);
      setError('Failed to create task');
    } finally {
      setLoading(false);
    }
  };

  const toggleTaskCompletion = async (taskId: number) => {
    try {
      setLoading(true);
      await taskApi.toggleTaskCompletion(taskId);
      await loadTasks(); // Refresh tasks
      setError('');
    } catch (err) {
      console.error('Error toggling task:', err);
      setError('Failed to update task');
    } finally {
      setLoading(false);
    }
  };

  const deleteTask = async (taskId: number) => {
    try {
      setLoading(true);
      await taskApi.deleteTask(taskId);
      await loadTasks(); // Refresh tasks
      setError('');
    } catch (err) {
      console.error('Error deleting task:', err);
      setError('Failed to delete task');
    } finally {
      setLoading(false);
    }
  };

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      setLoading(true);
      const response = await authApi.login(email, password);

      // Store the token
      localStorage.setItem('access_token', response.access_token);
      setIsLoggedIn(true);
      setShowAuthForm(null);
      setError('');

      // Load tasks after login
      await loadTasks();
    } catch (err) {
      console.error('Login error:', err);
      setError('Login failed. Please check your credentials.');
    } finally {
      setLoading(false);
    }
  };

  const handleRegister = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      setLoading(true);
      await userApi.createUser({
        email,
        name: name || undefined
      });

      // Automatically try to log in after registration
      const response = await authApi.login(email, password);

      // Store the token
      localStorage.setItem('access_token', response.access_token);
      setIsLoggedIn(true);
      setShowAuthForm(null);
      setError('');

      // Load tasks after registration/login
      await loadTasks();
    } catch (err) {
      console.error('Registration error:', err);
      setError('Registration failed. Email may already be in use.');
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    setIsLoggedIn(false);
    setTasks([]);
    setError('');
  };

  if (!isLoggedIn) {
    return (
      <div className="max-w-md mx-auto mt-12 p-8 bg-white rounded-lg shadow-lg">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-800 mb-2">Todo App</h1>
          <p className="text-gray-600">Manage your tasks efficiently</p>
        </div>

        {error && (
          <div className="mb-4 p-3 bg-red-100 text-red-700 rounded-md">
            {error}
          </div>
        )}

        {!showAuthForm ? (
          <div className="space-y-4">
            <button
              onClick={() => setShowAuthForm('login')}
              className="w-full px-4 py-2 bg-indigo-600 text-white rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
            >
              Login
            </button>
            <button
              onClick={() => setShowAuthForm('register')}
              className="w-full px-4 py-2 bg-gray-200 text-gray-800 rounded-md hover:bg-gray-300 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-500"
            >
              Register
            </button>
          </div>
        ) : (
          <form onSubmit={showAuthForm === 'login' ? handleLogin : handleRegister}>
            <div className="mb-4">
              <label htmlFor="email" className="block text-sm font-medium text-gray-700 mb-1">
                Email
              </label>
              <input
                type="email"
                id="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
                placeholder="Enter your email"
                required
              />
            </div>

            {showAuthForm === 'register' && (
              <div className="mb-4">
                <label htmlFor="name" className="block text-sm font-medium text-gray-700 mb-1">
                  Name (optional)
                </label>
                <input
                  type="text"
                  id="name"
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
                  placeholder="Enter your name"
                />
              </div>
            )}

            <div className="mb-4">
              <label htmlFor="password" className="block text-sm font-medium text-gray-700 mb-1">
                Password
              </label>
              <input
                type="password"
                id="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
                placeholder="Enter your password"
                required
              />
            </div>

            <button
              type="submit"
              disabled={loading}
              className={`w-full px-4 py-2 rounded-md text-white ${
                loading
                  ? 'bg-gray-400 cursor-not-allowed'
                  : 'bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500'
              }`}
            >
              {loading ? 'Processing...' : showAuthForm === 'login' ? 'Login' : 'Register'}
            </button>

            <button
              type="button"
              onClick={() => {
                setShowAuthForm(null);
                setError('');
              }}
              className="w-full mt-2 px-4 py-2 bg-gray-200 text-gray-800 rounded-md hover:bg-gray-300 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-500"
            >
              Back
            </button>
          </form>
        )}
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto">
      <div className="text-center mb-8">
        <h1 className="text-4xl font-bold text-gray-800 mb-2">Todo App</h1>
        <p className="text-gray-600">Manage your tasks efficiently</p>

        <div className="mt-4 flex justify-center space-x-4">
          <span className="text-sm text-gray-500">Welcome!</span>
          <button
            onClick={handleLogout}
            className="text-sm text-indigo-600 hover:text-indigo-800"
          >
            Logout
          </button>
        </div>
      </div>

      {/* Add Task Form */}
      <div className="mb-8 p-6 bg-white rounded-lg shadow">
        <h2 className="text-xl font-semibold text-gray-800 mb-4">Add New Task</h2>

        {error && (
          <div className="mb-4 p-3 bg-red-100 text-red-700 rounded-md">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="mb-4">
            <label htmlFor="title" className="block text-sm font-medium text-gray-700 mb-1">
              Title *
            </label>
            <input
              type="text"
              id="title"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
              placeholder="Enter task title"
              required
            />
          </div>

          <div className="mb-4">
            <label htmlFor="description" className="block text-sm font-medium text-gray-700 mb-1">
              Description
            </label>
            <textarea
              id="description"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              rows={3}
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
              placeholder="Enter task description (optional)"
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className={`px-4 py-2 rounded-md text-white ${
              loading
                ? 'bg-gray-400 cursor-not-allowed'
                : 'bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500'
            }`}
          >
            {loading ? 'Adding...' : 'Add Task'}
          </button>
        </form>
      </div>

      {/* Tasks List */}
      <div className="bg-white rounded-lg shadow overflow-hidden">
        <div className="px-6 py-4 border-b border-gray-200">
          <h2 className="text-xl font-semibold text-gray-800">Your Tasks</h2>
          <p className="text-sm text-gray-600 mt-1">
            Showing {tasks.length} task{tasks.length !== 1 ? 's' : ''}
          </p>
        </div>

        {loading && (
          <div className="p-8 text-center">
            <p className="text-gray-600">Loading tasks...</p>
          </div>
        )}

        {!loading && tasks.length === 0 && (
          <div className="p-8 text-center">
            <p className="text-gray-600">No tasks found. Add a new task to get started!</p>
          </div>
        )}

        {!loading && tasks.length > 0 && (
          <ul className="divide-y divide-gray-200">
            {tasks.map((task) => (
              <li key={task.id} className="px-6 py-4">
                <div className="flex items-start">
                  <div className="flex items-center h-5">
                    <input
                      id={`task-${task.id}`}
                      type="checkbox"
                      checked={task.completed}
                      onChange={() => toggleTaskCompletion(task.id)}
                      className="focus:ring-indigo-500 h-4 w-4 text-indigo-600 border-gray-300 rounded"
                    />
                  </div>
                  <div className="ml-3 flex-1 min-w-0">
                    <label
                      htmlFor={`task-${task.id}`}
                      className={`text-base font-medium ${task.completed ? 'text-gray-500 line-through' : 'text-gray-800'}`}
                    >
                      {task.title}
                    </label>
                    {task.description && (
                      <p className={`text-sm ${task.completed ? 'text-gray-400' : 'text-gray-600'} mt-1`}>
                        {task.description}
                      </p>
                    )}
                    <p className="text-xs text-gray-500 mt-1">
                      Created: {new Date(task.created_at).toLocaleString()}
                    </p>
                  </div>
                  <div className="ml-4 flex-shrink-0">
                    <button
                      onClick={() => deleteTask(task.id)}
                      className="inline-flex items-center px-3 py-1 border border-transparent text-sm leading-4 font-medium rounded-md text-red-700 bg-red-100 hover:bg-red-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500"
                    >
                      Delete
                    </button>
                  </div>
                </div>
              </li>
            ))}
          </ul>
        )}
      </div>

      <footer className="mt-8 text-center text-gray-500 text-sm">
        <p>Full-Stack Todo Application - Phase II</p>
      </footer>
    </div>
  );
}