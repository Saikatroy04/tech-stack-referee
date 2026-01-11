# Development Notes

## Project: AWS Deployment Referee

### Current Status
✅ Frontend complete with form and UI
✅ Dynamic comparison logic implemented
✅ Neutral, objective language throughout
✅ No backend/API required - works in browser

### Features Implemented
- Interactive 5-field form
- Real-time validation
- Loading states and animations
- Comparison summary generation
- Detailed analysis for EC2, Lambda, ECS
- Trade-off comparison table
- Fit scenarios (not "best-fit")

### Neutral Language Guidelines
❌ Avoid: "best option", "recommended", "you should"
✅ Use: "best fit when...", "trade-off:", "depends on"

### Technical Stack
- Frontend: HTML, CSS, JavaScript (vanilla)
- Backend: Flask + OpenAI/Claude (optional)
- No dependencies required for basic functionality

### Future Enhancements
- [ ] Add AI integration (OpenAI/Claude)
- [ ] Deploy to hosting platform
- [ ] Add more AWS services
- [ ] User preference saving
- [ ] Export comparison as PDF

### Notes
- All comparisons are context-dependent
- No service is eliminated as an option
- Focus on trade-offs, not absolutes

---
Last updated: 2026-01-11
