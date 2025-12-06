/**
 * Project Form Override
 * Extends native ERPNext Project with advanced PM features
 */

frappe.ui.form.on('Project', {
	refresh: function(frm) {
		// Only show advanced features if enabled
		if (frm.doc.enable_advanced_pm) {
			add_advanced_buttons(frm);
			setup_methodology_specific_ui(frm);
			add_dashboard_button(frm);
		}
		
		// Add setup button if not yet enabled
		if (!frm.doc.enable_advanced_pm && !frm.is_new()) {
			frm.add_custom_button(__('Enable Advanced PM'), function() {
				enable_advanced_pm(frm);
			}, __('Actions'));
		}
	},
	
	enable_advanced_pm: function(frm) {
		// When toggled, refresh to show/hide fields
		frm.refresh();
		
		// Show helpful message
		if (frm.doc.enable_advanced_pm) {
			frappe.show_alert({
				message: __('Advanced Project Management features enabled!'),
				indicator: 'green'
			}, 3);
		}
	},
	
	project_methodology: function(frm) {
		// When methodology changes, update UI
		if (frm.doc.enable_advanced_pm && frm.doc.project_methodology) {
			setup_methodology_specific_ui(frm);
			frappe.show_alert({
				message: __('Methodology set to') + ': ' + frm.doc.project_methodology,
				indicator: 'blue'
			}, 3);
		}
	}
});

function enable_advanced_pm(frm) {
	// Enable advanced PM and set default methodology
	frappe.call({
		method: 'advanced_projects_addon.api.get_default_methodology',
		callback: function(r) {
			if (r.message) {
				frm.set_value('enable_advanced_pm', 1);
				frm.set_value('project_methodology', r.message.default_methodology || 'Agile');
				frm.save();
			}
		}
	});
}

function add_advanced_buttons(frm) {
	// Remove existing custom buttons to avoid duplicates
	frm.clear_custom_buttons();
	
	const methodology = frm.doc.project_methodology;
	
	// Methodology-specific create buttons
	if (methodology === 'Agile') {
		frm.add_custom_button(__('Sprint'), function() {
			create_sprint(frm);
		}, __('Create'));
		
		frm.add_custom_button(__('User Story'), function() {
			create_user_story(frm);
		}, __('Create'));
	}
	
	if (methodology === 'Waterfall') {
		frm.add_custom_button(__('Phase'), function() {
			create_phase(frm);
		}, __('Create'));
		
		frm.add_custom_button(__('Milestone'), function() {
			create_milestone(frm);
		}, __('Create'));
	}
	
	if (methodology === 'Lean') {
		frm.add_custom_button(__('Kanban Card'), function() {
			create_kanban_card(frm);
		}, __('Create'));
		
		frm.add_custom_button(__('Waste Log'), function() {
			create_waste_log(frm);
		}, __('Create'));
	}
	
	// Common buttons for all methodologies
	frm.add_custom_button(__('Risk'), function() {
		create_risk(frm);
	}, __('Create'));
	
	frm.add_custom_button(__('Issue'), function() {
		create_issue(frm);
	}, __('Create'));
	
	frm.add_custom_button(__('Change Request'), function() {
		create_change_request(frm);
	}, __('Create'));
}

function setup_methodology_specific_ui(frm) {
	// Add methodology indicator
	const methodology = frm.doc.project_methodology;
	const phase = frm.doc.project_phase_pmi;
	
	// Add indicator badges
	if (methodology) {
		let color = 'blue';
		if (methodology === 'Agile') color = 'green';
		else if (methodology === 'Waterfall') color = 'blue';
		else if (methodology === 'Lean') color = 'orange';
		else if (methodology === 'Hybrid') color = 'purple';
		
		frm.dashboard.set_headline_alert(
			`<div style="padding: 10px;">
				<span class="indicator ${color}">${methodology}</span>
				${phase ? '<span class="indicator gray">' + phase + '</span>' : ''}
			</div>`
		);
	}
}

function add_dashboard_button(frm) {
	// Add dashboard button in the form toolbar
	if (!frm.is_new()) {
		frm.add_custom_button(__('📊 Project Dashboard'), function() {
			show_project_dashboard(frm);
		}).addClass('btn-primary');
	}
}

function show_project_dashboard(frm) {
	// Fetch dashboard data and show in dialog
	frappe.call({
		method: 'advanced_projects_addon.api.get_project_dashboard',
		args: {
			project: frm.doc.name
		},
		callback: function(r) {
			if (r.message) {
				display_dashboard_dialog(frm, r.message);
			}
		}
	});
}

function display_dashboard_dialog(frm, data) {
	// Create dashboard dialog
	let html = generate_dashboard_html(data);
	
	let d = new frappe.ui.Dialog({
		title: __('Project Dashboard: ') + frm.doc.name,
		fields: [
			{
				fieldtype: 'HTML',
				options: html
			}
		],
		size: 'extra-large'
	});
	
	d.show();
}

function generate_dashboard_html(data) {
	const project = data.project || {};
	const counts = data.counts || {};
	const methodology_data = data.methodology_data || {};
	const health = data.health || {};
	
	let html = `
		<div class="project-dashboard" style="padding: 20px;">
			<!-- Project Health & Completion -->
			<div class="row">
				<div class="col-md-6">
					<div class="card" style="padding: 15px; margin-bottom: 20px; background: #f8f9fa;">
						<h4>Project Health: 
							<span class="indicator ${health.color}">${health.status}</span>
							<span class="badge" style="font-size: 18px;">${health.health_score}/100</span>
						</h4>
					</div>
				</div>
				<div class="col-md-6">
					<div class="card" style="padding: 15px; margin-bottom: 20px; background: #f8f9fa;">
						<h4>Completion: 
							<span class="badge" style="font-size: 18px; background: #5cb85c;">${project.completion_percentage || 0}%</span>
						</h4>
						<div class="progress" style="height: 25px; margin-top: 10px;">
							<div class="progress-bar progress-bar-success" role="progressbar" 
								style="width: ${project.completion_percentage || 0}%; font-size: 14px; line-height: 25px;">
								${counts.completed_tasks || 0} / ${counts.total_tasks || 0} Tasks
							</div>
						</div>
					</div>
				</div>
			</div>
			
			<!-- Key Metrics -->
			<div class="row">
				<div class="col-md-3">
					<div class="card" style="padding: 15px; text-align: center;">
						<h5>Team Members</h5>
						<h2>${counts.team_members || 0}</h2>
						<small>${counts.total_tasks || 0} Total Tasks</small>
					</div>
				</div>
				<div class="col-md-3">
					<div class="card" style="padding: 15px; text-align: center;">
						<h5>High Risks</h5>
						<h2 style="color: #d9534f;">${counts.high_risks || 0}</h2>
					</div>
				</div>
				<div class="col-md-3">
					<div class="card" style="padding: 15px; text-align: center;">
						<h5>Open Issues</h5>
						<h2 style="color: #f0ad4e;">${counts.open_issues || 0}</h2>
					</div>
				</div>
				<div class="col-md-3">
					<div class="card" style="padding: 15px; text-align: center;">
						<h5>Pending CRs</h5>
						<h2 style="color: #5bc0de;">${counts.pending_change_requests || 0}</h2>
					</div>
				</div>
			</div>
			
			<!-- Budget -->
			<div class="row" style="margin-top: 20px;">
				<div class="col-md-6">
					<div class="card" style="padding: 15px;">
						<h5>Budget Overview</h5>
						<p><strong>Planned:</strong> ${format_currency(project.budget || 0)}</p>
						<p><strong>Actual:</strong> ${format_currency(project.actual_cost || 0)}</p>
						${project.budget_variance ? `<p><strong>Variance:</strong> <span style="color: ${project.budget_variance >= 0 ? 'green' : 'red'}">${format_currency(project.budget_variance)}</span></p>` : ''}
					</div>
				</div>
				<div class="col-md-6">
					<div class="card" style="padding: 15px;">
						<h5>Methodology: ${project.methodology}</h5>
						${generate_methodology_specific_html(project.methodology, methodology_data)}
					</div>
				</div>
			</div>
		</div>
	`;
	
	return html;
}

function generate_methodology_specific_html(methodology, data) {
	if (methodology === 'Agile') {
		return `
			<p><strong>Sprints:</strong> ${data.sprints || 0}</p>
			<p><strong>Active Sprints:</strong> ${data.active_sprints || 0}</p>
			<p><strong>User Stories:</strong> ${data.user_stories || 0}</p>
		`;
	} else if (methodology === 'Waterfall') {
		return `
			<p><strong>Phases:</strong> ${data.phases || 0}</p>
			<p><strong>Milestones:</strong> ${data.milestones || 0}</p>
		`;
	} else if (methodology === 'Lean') {
		return `
			<p><strong>Kanban Cards:</strong> ${data.kanban_cards || 0}</p>
			<p><strong>Waste Logs:</strong> ${data.waste_logs || 0}</p>
		`;
	}
	return '<p>No methodology-specific data</p>';
}

function format_currency(amount) {
	return frappe.format(amount, {fieldtype: 'Currency'});
}

// Create functions
function create_sprint(frm) {
	frappe.new_doc('AP Sprint', {
		project: frm.doc.name
	});
}

function create_user_story(frm) {
	frappe.new_doc('AP User Story', {
		project: frm.doc.name
	});
}

function create_phase(frm) {
	frappe.new_doc('AP Phase', {
		project: frm.doc.name
	});
}

function create_milestone(frm) {
	frappe.new_doc('AP Milestone', {
		project: frm.doc.name
	});
}

function create_kanban_card(frm) {
	frappe.new_doc('AP Kanban Card', {
		project: frm.doc.name
	});
}

function create_waste_log(frm) {
	frappe.new_doc('AP Waste Log', {
		project: frm.doc.name
	});
}

function create_risk(frm) {
	frappe.new_doc('AP Risk Register', {
		project: frm.doc.name
	});
}

function create_issue(frm) {
	frappe.new_doc('AP Issue Log', {
		project: frm.doc.name
	});
}

function create_change_request(frm) {
	frappe.new_doc('AP Change Request', {
		project: frm.doc.name
	});
}
