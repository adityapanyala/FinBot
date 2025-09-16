# FinBot Frontend (Vite + React)

Modern, fast frontend for FinBot built with Vite and React.

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ 
- npm or yarn

### Installation

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Set up environment:**
   ```bash
   cp .env.example .env
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```

4. **Open browser:**
   Navigate to `http://localhost:3000`

## 🛠️ Available Scripts

- `npm run dev` - Start development server with hot reload
- `npm run build` - Build for production
- `npm run preview` - Preview production build locally
- `npm run lint` - Run ESLint

## 🏗️ Tech Stack

- **Framework**: React 18
- **Build Tool**: Vite 5
- **Styling**: Tailwind CSS
- **Routing**: React Router v6
- **HTTP Client**: Axios
- **Icons**: Lucide React

## 🎨 Features

- ⚡ Lightning fast development with Vite
- 🎯 Modern React with hooks and context
- 🎨 Beautiful UI with Tailwind CSS
- 📱 Fully responsive design
- 🇮🇳 Indian financial context and terminology
- 🔐 JWT authentication
- 💬 Real-time chat interface
- 📊 Financial dashboard and analytics

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
VITE_API_URL=http://localhost:8000/api/v1
VITE_NODE_ENV=development
```

### API Integration

The frontend connects to the FastAPI backend running on port 8000. Make sure the backend is running before starting the frontend.

## 📁 Project Structure

```
frontend-vite/
├── src/
│   ├── components/
│   │   └── common/          # Reusable components
│   ├── contexts/            # React contexts (auth, etc.)
│   ├── pages/              # Page components
│   ├── services/           # API services
│   ├── styles/             # Global styles
│   ├── App.jsx             # Main app component
│   └── main.jsx            # Entry point
├── public/                 # Static assets
├── index.html              # HTML template
├── vite.config.js          # Vite configuration
└── tailwind.config.js      # Tailwind configuration
```

## 🚀 Deployment

### Build for Production

```bash
npm run build
```

This creates a `dist` folder with optimized production files.

### Preview Production Build

```bash
npm run preview
```

## 🇮🇳 Indian Financial Features

- PPF, ELSS, and Section 80C guidance
- Indian tax planning tools
- INR currency formatting
- Indian city selection
- Cultural financial context
- Local investment options

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.
