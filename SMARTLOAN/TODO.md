# TODO - Dashboard Restructuring

## Phase 1: Plan Confirmation
- [x] Analyze existing codebase (base.html, style.css, dashboard/home.html)
- [x] Create implementation plan with 60/30/10 dark theme
- [x] Get user confirmation

## Phase 2: Implementation
- [ ] Update templates/base.html - Replace navbar with fixed collapsible sidebar
- [ ] Update static/css/style.css - Apply 60/30/10 dark theme palette and sidebar styles

## Phase 3: Design Specifications

### 60/30/10 Dark Theme Palette
- **60% (Background)**: `#0f172a` - Deep slate (main content background)
- **30% (Sidebar/Cards)**: `#1e293b` - Slate-800 (sidebar, card backgrounds)
- **10% (Accent)**: `#06b6d4` - Cyan-500 (action buttons, key data, active states)

### Sidebar Specifications
- Fixed position: left
- Collapsed width: 72px (icons + tooltip)
- Expanded width: 280px
- Transition: 300ms ease
- Trigger: hover or click
- Always accessible during scrolling

### Modern UI Elements
- Smooth transitions and animations
- Dark theme consistency across all components
- High-tech loan management vibe
- Clean minimalist design
