# Medical Report Analyzer - Frontend

A beautiful and modern React frontend for the Medical Report Analyzer AI system.

## Features

- ✨ Modern, responsive UI design with Tailwind CSS
- 🎨 Smooth animations with Framer Motion
- 📊 Interactive charts and data visualizations
- 📱 Mobile-friendly interface
- ⚡ Fast performance with Vite
- 🔒 Secure file uploads
- 📈 Real-time analysis display
- 💾 Report history management

## Tech Stack

- **React 18** - UI framework
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Framer Motion** - Animations
- **Recharts & Chart.js** - Data visualization
- **Axios** - HTTP client
- **React Router** - Navigation
- **Zustand** - State management
- **React Hot Toast** - Notifications

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── Cards.jsx        # Data display cards
│   │   ├── Charts.jsx       # Chart components
│   │   ├── FormElements.jsx # Forms and file upload
│   │   ├── Layout.jsx       # Navbar and footer
│   │   └── index.js         # Component exports
│   ├── pages/
│   │   ├── Home.jsx         # Landing page
│   │   ├── Upload.jsx       # Report upload
│   │   ├── Dashboard.jsx    # Analysis dashboard
│   │   └── Reports.jsx      # Report history
│   ├── services/
│   │   └── api.js           # API integration
│   ├── store.js             # Global state
│   ├── App.jsx              # Main app component
│   ├── main.jsx             # Entry point
│   └── index.css            # Global styles
├── public/                  # Static assets
├── package.json
├── vite.config.js
├── tailwind.config.js
├── postcss.config.js
└── README.md
```

## Getting Started

### Prerequisites

- Node.js 16+ and npm/yarn installed
- Backend API running on localhost:8000

### Installation

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   # or
   yarn install
   ```

3. **Create environment file**
   ```bash
   cp .env.example .env.local
   ```

4. **Start development server**
   ```bash
   npm run dev
   # or
   yarn dev
   ```

   The app will open at `http://localhost:5173`

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint
- `npm run format` - Format code with Prettier

## Key Pages

### Home Page (`/`)
- Landing page with feature showcase
- Call-to-action buttons
- Feature highlights
- How it works section

### Upload Page (`/upload`)
- Drag-and-drop file upload
- Patient information form
- File validation
- Processing status

### Dashboard (`/dashboard`)
- Latest analysis results
- Health metrics display
- Statistical charts
- Health recommendations

### Reports (`/reports`)
- List of all uploaded reports
- Report status indicators
- Delete functionality
- Quick access to analysis

## API Integration

The frontend communicates with the backend API at `http://localhost:8000/api/v1`

### Key API Endpoints

- `POST /reports/upload` - Upload medical report
- `GET /reports/user/{user_id}` - Get user's reports
- `GET /reports/{report_id}` - Get specific report
- `GET /reports/{report_id}/analysis` - Get health assessment
- `DELETE /reports/{report_id}` - Delete report

## Styling

The project uses Tailwind CSS with custom extensions for:

- Color palette (primary, success, warning, danger)
- Custom component classes (.btn-primary, .card, .badge-*, etc.)
- Animations and transitions
- Responsive design patterns

## Component Hierarchy

```
App
├── Navbar
├── Pages (Router)
│   ├── Home
│   ├── Upload
│   ├── Dashboard
│   │   ├── HealthStatus
│   │   ├── MetricCard
│   │   ├── HistogramChart
│   │   └── Recommendations
│   └── Reports
│       └── ReportList
└── Footer
```

## State Management

Using Zustand for simple, efficient state management:

- `useStore` - User authentication state
- `useReportStore` - Report management state

## Performance Optimizations

- Code splitting with React Router
- Lazy loading of components
- Optimized chart rendering
- Image optimization
- CSS minification
- JavaScript bundling and minification

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Deployment

### Build for Production

```bash
npm run build
```

Output will be in the `dist/` directory.

### Deploy to Vercel

```bash
npm install -g vercel
vercel
```

### Deploy to Netlify

```bash
npm run build
# Upload dist/ folder to Netlify
```

## Configuration

### Tailwind CSS Configuration

Customize colors and fonts in `tailwind.config.js`

### Vite Configuration

API proxy settings in `vite.config.js`:

```javascript
proxy: {
  '/api': {
    target: 'http://localhost:8000',
    changeOrigin: true,
  },
}
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Format code: `npm run format`
4. Lint code: `npm run lint`
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please refer to the main project README or create an issue on GitHub.
