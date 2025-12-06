/**
 * Task Form Override
 * Extends native ERPNext Task with methodology-specific fields
 */

frappe.ui.form.on('Task', {
	refresh: function(frm) {
		// Check if project has advanced PM enabled
		if (frm.doc.project) {
			check_project_methodology(frm);
		}
	},
	
	project: function(frm) {
		// When project changes, check methodology
		if (frm.doc.project) {
			check_project_methodology(frm);
		}
	},
	
	sprint: function(frm) {
		// Validate sprint belongs to project
		if (frm.doc.sprint && frm.doc.project) {
			frappe.call({
				method: 'frappe.client.get_value',
				args: {
					doctype: 'AP Sprint',
					filters: {name: frm.doc.sprint},
					fieldname: 'project'
				},
				callback: function(r) {
					if (r.message && r.message.project !== frm.doc.project) {
						frappe.msgprint(__('Sprint does not belong to the selected project'));
						frm.set_value('sprint', '');
					}
				}
			});
		}
	},
	
	phase: function(frm) {
		// Validate phase belongs to project
		if (frm.doc.phase && frm.doc.project) {
			frappe.call({
				method: 'frappe.client.get_value',
				args: {
					doctype: 'AP Phase',
					filters: {name: frm.doc.phase},
					fieldname: 'project'
				},
				callback: function(r) {
					if (r.message && r.message.project !== frm.doc.project) {
						frappe.msgprint(__('Phase does not belong to the selected project'));
						frm.set_value('phase', '');
					}
				}
			});
		}
	}
});

function check_project_methodology(frm) {
	frappe.call({
		method: 'frappe.client.get_value',
		args: {
			doctype: 'Project',
			filters: {name: frm.doc.project},
			fieldname: ['enable_advanced_pm', 'project_methodology']
		},
		callback: function(r) {
			if (r.message && r.message.enable_advanced_pm) {
				const methodology = r.message.project_methodology;
				setup_task_for_methodology(frm, methodology);
				
				// Show methodology indicator
				frm.dashboard.set_headline_alert(
					`<div style="padding: 5px;">
						<span class="indicator blue">Project Methodology: ${methodology}</span>
					</div>`
				);
			}
		}
	});
}

function setup_task_for_methodology(frm, methodology) {
	// Show/hide fields based on methodology
	
	// Agile - show sprint and story points
	if (methodology === 'Agile') {
		frm.set_df_property('sprint', 'hidden', 0);
		frm.set_df_property('story_points', 'hidden', 0);
		frm.set_df_property('phase', 'hidden', 1);
		frm.set_df_property('wbs_code', 'hidden', 1);
	}
	// Waterfall - show phase and WBS code
	else if (methodology === 'Waterfall') {
		frm.set_df_property('phase', 'hidden', 0);
		frm.set_df_property('wbs_code', 'hidden', 0);
		frm.set_df_property('sprint', 'hidden', 1);
		frm.set_df_property('story_points', 'hidden', 1);
	}
	// Lean - show all for flexibility
	else if (methodology === 'Lean') {
		frm.set_df_property('sprint', 'hidden', 1);
		frm.set_df_property('story_points', 'hidden', 1);
		frm.set_df_property('phase', 'hidden', 1);
		frm.set_df_property('wbs_code', 'hidden', 1);
	}
	// Hybrid - show all
	else if (methodology === 'Hybrid') {
		frm.set_df_property('sprint', 'hidden', 0);
		frm.set_df_property('story_points', 'hidden', 0);
		frm.set_df_property('phase', 'hidden', 0);
		frm.set_df_property('wbs_code', 'hidden', 0);
	}
	
	frm.refresh_fields();
}
