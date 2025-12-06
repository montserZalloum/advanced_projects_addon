# Advanced Projects Addon for ERPNext### Project Module Addon



**Version:** 1.0.0  Advanced Methodologies & Features by Aurevia®

**By:** Aurevia®  

**License:** AGPL-3.0### Installation



## 🎯 What is This?You can install this app using the [bench](https://github.com/frappe/bench) CLI:



The **Advanced Projects Addon** extends ERPNext's native Projects module with professional project management methodologies (Agile, Waterfall, Lean, Hybrid) based on PMI-PMP® standards.```bash

cd $PATH_TO_YOUR_BENCH

### Why Use This?bench get-app $URL_OF_THIS_REPO --branch develop

bench install-app advanced_projects_addon

✅ **Extends, Doesn't Replace** - Uses native Project & Task doctypes  ```

✅ **Zero Core Changes** - All via hooks, safe for ERPNext upgrades  

✅ **Methodology-Aware** - UI adapts to your chosen approach  ### Contributing

✅ **First-Run Wizard** - Easy setup on first access  

✅ **Professional Tools** - Risks, issues, changes, dashboards  This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:



---```bash

cd apps/advanced_projects_addon

## 📦 Installationpre-commit install

```

```bash

# From your bench directoryPre-commit is configured to use the following tools for checking and formatting your code:

cd ~/frappe-bench

- ruff

# Get the app- eslint

bench get-app advanced_projects_addon- prettier

- pyupgrade

# Install on site

bench --site yoursite.com install-app advanced_projects_addon### License



# Run setup (creates custom fields on Project/Task)agpl-3.0

bench --site yoursite.com execute advanced_projects_addon.install.after_install

# Build assets
bench build --app advanced_projects_addon

# Restart
bench restart
```

---

## 🚀 Quick Start

### Step 1: First-Run Wizard
1. Navigate to **Projects** module  
2. Wizard appears automatically  
3. Select methodologies: Agile, Waterfall, Lean, Hybrid  
4. Choose default methodology  
5. Complete setup  

### Step 2: Enable on Project
1. Open any Project  
2. Check **"Enable Advanced Project Management"**  
3. Select **Methodology** (Agile/Waterfall/Lean/Hybrid)  
4. Save  

### Step 3: Start Using
- For **Agile**: Create Sprints, User Stories, add story points to Tasks  
- For **Waterfall**: Create Phases, Milestones, assign Tasks to Phases  
- For **Lean**: Create Kanban Cards, log Wastes  
- For **All**: Track Risks, Issues, Change Requests  

---

## 📚 What You Get

### 🆕 New Doctypes (13 Total)

| Doctype | Used In | Purpose |
|---------|---------|---------|
| **AP Sprint** | Agile | Sprint planning & velocity tracking |
| **AP User Story** | Agile | User stories with acceptance criteria |
| **AP Phase** | Waterfall | Project phase management |
| **AP Milestone** | Waterfall | Key deliverables |
| **AP Kanban Card** | Lean | Visual workflow management |
| **AP Waste Log** | Lean | Track & eliminate 7 wastes |
| **AP Risk Register** | All | Risk tracking with scores |
| **AP Issue Log** | All | Enhanced issue management |
| **AP Change Request** | All | Formal change control |
| **AP Settings** | Config | Global settings |
| **AP Project Constraint** | Support | Child table |
| **AP Project Assumption** | Support | Child table |
| **AP Success Criteria** | Support | Child table |

### ➕ Custom Fields on Native Doctypes

**On Project:**
- `enable_advanced_pm` (Check)
- `project_methodology` (Select)
- `project_phase_pmi` (Select)
- `sponsor` (Link: User)
- `planned_budget` (Currency)
- `constraints`, `assumptions`, `success_criteria` (Tables)

**On Task:**
- `story_points` (Int) - for Agile
- `sprint` (Link: AP Sprint)
- `wbs_code` (Data) - for Waterfall
- `phase` (Link: AP Phase)

---

## 🎨 UI Enhancements

### Project Form
- **Dashboard Button** → Click 📊 to see project health, metrics, budget variance
- **Create Buttons** → Quick-create Sprints, Phases, Risks, Issues, CRs
- **Methodology Badges** → Visual indicators for methodology & phase
- **Dynamic Fields** → Shows/hides fields based on methodology

### Task Form
- **Auto-Validation** → Ensures Sprint/Phase belongs to project
- **Methodology Indicator** → Shows project methodology
- **Smart Fields** → Story points (Agile), WBS code (Waterfall), etc.

### Project List
- **Methodology Badges** → See methodology at a glance
- **Custom Filters** → Filter by methodology
- **Enhanced Indicators** → Color-coded by methodology

---

## 🔌 API Methods (Whitelisted)

```python
# Check wizard status
advanced_projects_addon.api.check_wizard_status()

# Complete wizard
advanced_projects_addon.api.complete_wizard(enabled_methodologies, default_methodology)

# Get default methodology
advanced_projects_addon.api.get_default_methodology()

# Get project dashboard data
advanced_projects_addon.api.get_project_dashboard(project)

# Get methodology statistics
advanced_projects_addon.api.get_methodology_stats()
```

---

## 🛠️ Configuration

### AP Settings
Access: `Advanced Projects Addon > AP Settings`

- **Wizard Completed:** Auto-set after wizard
- **Enabled Methodologies:** Which ones to use
- **Default Methodology:** For new projects
- **Feature Toggles:** Dashboards, risk mgmt, change mgmt

**Reset Wizard:** Uncheck "Wizard Completed" → refresh

---

## 👥 Roles

### Created Automatically
- **AP Project Manager** → Full access
- **AP Team Member** → Create & edit assigned
- **AP Stakeholder** → Read-only

### Assign to Users
User master → Add role: AP Project Manager / AP Team Member / AP Stakeholder

---

## 🐛 Troubleshooting

**Wizard not showing?**
```bash
# Clear cache
bench --site yoursite.com clear-cache

# Check AP Settings
# Ensure "Wizard Completed" is unchecked
```

**Custom fields not visible?**
```bash
# Re-run install
bench --site yoursite.com execute advanced_projects_addon.install.after_install

# Clear cache
bench --site yoursite.com clear-cache

# Restart
bench restart
```

**JS/CSS not loading?**
```bash
# Rebuild
bench build --app advanced_projects_addon

# Hard refresh browser (Ctrl+Shift+R)

# Restart
bench restart
```

---

## 📖 Architecture

### Design Principles
1. **Extension Pattern** → Native doctypes remain unchanged
2. **Hook-Based** → All via `hooks.py`, no core edits
3. **Clean Separation** → Addon in separate app folder
4. **Reversible** → Can uninstall cleanly

### Key Files
- `hooks.py` → Doctype JS overrides, doc events, custom fields
- `install.py` → Post-install: custom fields, roles, settings
- `api.py` → Whitelisted methods for dashboards & wizard
- `overrides/project.py` → Project validation logic
- `overrides/task.py` → Task validation logic
- `public/js/` → Client-side form/list enhancements
- `public/css/` → Custom styling

---

## 🔄 Uninstall

```bash
# Uninstall app
bench --site yoursite.com uninstall-app advanced_projects_addon

# Remove from bench
bench remove-app advanced_projects_addon
```

**Note:** Custom fields will remain in database but won't be visible. Projects revert to native behavior.

---

## 📞 Support

- **Email:** info@ygroup.jp
- **Issues:** GitHub Issues
- **Docs:** *(Coming soon)*

---

## 📄 License

AGPL-3.0 - Free and open source

---

## 🙏 Credits

**Developed by Aurevia®**  
Based on PMI-PMP® standards  
Built with ❤️ for ERPNext

---

## ✨ Roadmap

- [ ] Burndown chart widget
- [ ] Velocity trend reports
- [ ] Gantt integration
- [ ] Mobile app support
- [ ] Templates library

---

**Ready to transform your project management? Install now!** 🚀
