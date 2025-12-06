/**
 * Advanced Projects Addon - Main initialization
 * Checks if wizard is completed and redirects if needed
 */

frappe.provide('advanced_projects');

$(document).ready(function() {
	// Check if we're on Projects workspace or module page
	if (frappe.session && frappe.session.user && frappe.session.user !== 'Guest') {
		check_wizard_status();
	}
});

function check_wizard_status() {
	// Check AP Settings for wizard completion
	frappe.call({
		method: 'advanced_projects_addon.api.check_wizard_status',
		callback: function(r) {
			console.log('Wizard status check:', r.message);
			if (r.message && !r.message.wizard_completed) {
				console.log('Wizard not completed, showing wizard...');
				// Show wizard immediately
				setTimeout(function() {
					show_methodology_wizard();
				}, 1000);
			}
		}
	});
}

// Also expose function globally for manual testing
window.show_ap_wizard = function() {
	show_methodology_wizard();
};

function show_methodology_wizard() {
	// Create wizard dialog
	let d = new frappe.ui.Dialog({
		title: __('Welcome to Advanced Project Management'),
		fields: [
			{
				fieldtype: 'HTML',
				options: `
					<div class="wizard-intro" style="padding: 20px; text-align: center;">
						<h3>🎯 Configure Your Project Methodologies</h3>
						<p>Select the project management methodologies you want to use in your organization.</p>
						<p>You can change these settings later from AP Settings.</p>
					</div>
				`
			},
			{
				fieldname: 'enabled_methodologies',
				label: __('Select Methodologies'),
				fieldtype: 'MultiCheck',
				reqd: 1,
				options: [
					{ label: __('Agile'), value: 'Agile', description: 'Iterative development with sprints, user stories, and burndown charts' },
					{ label: __('Waterfall'), value: 'Waterfall', description: 'Sequential phases with clear milestones and deliverables' },
					{ label: __('Lean'), value: 'Lean', description: 'Focus on waste elimination, flow optimization, and continuous improvement' },
					{ label: __('Hybrid'), value: 'Hybrid', description: 'Combine multiple methodologies for flexibility' }
				]
			},
			{
				fieldname: 'default_methodology',
				label: __('Default Methodology'),
				fieldtype: 'Select',
				reqd: 1,
				options: '\nAgile\nWaterfall\nLean\nHybrid',
				description: 'Default methodology for new projects'
			}
		],
		primary_action_label: __('Complete Setup'),
		primary_action: function(values) {
			console.log('Primary action clicked, values:', values);
			complete_wizard(values, d);
		},
		secondary_action_label: __('Skip for Now'),
		secondary_action: function() {
			console.log('Secondary action clicked');
			d.hide();
			frappe.msgprint(__('You can configure methodologies later from AP Settings'));
		}
	});
	
	d.show();
	d.$wrapper.find('.modal-dialog').css('max-width', '600px');
	
	console.log('Wizard dialog shown');
}

function complete_wizard(values, dialog) {
	console.log('Complete wizard called with values:', values);
	
	if (!values.enabled_methodologies || values.enabled_methodologies.length === 0) {
		frappe.msgprint(__('Please select at least one methodology'));
		return;
	}
	
	console.log('Calling API with:', {
		enabled_methodologies: values.enabled_methodologies.join(','),
		default_methodology: values.default_methodology
	});
	
	frappe.call({
		method: 'advanced_projects_addon.api.complete_wizard',
		args: {
			enabled_methodologies: values.enabled_methodologies.join(','),
			default_methodology: values.default_methodology
		},
		callback: function(r) {
			console.log('API Response:', r);
			if (r.message && r.message.success) {
				dialog.hide();
				frappe.show_alert({
					message: __('Methodology configuration completed successfully!'),
					indicator: 'green'
				}, 5);
				
				// Refresh the page to load enhanced UI
				setTimeout(function() {
					window.location.reload();
				}, 1500);
			} else {
				frappe.msgprint({
					title: __('Error'),
					indicator: 'red',
					message: r.message ? r.message.message : __('Error saving settings. Please try again.')
				});
			}
		},
		error: function(r) {
			console.error('Wizard error:', r);
			frappe.msgprint({
				title: __('Error'),
				indicator: 'red',
				message: r.message || __('Error saving settings. Please try again.')
			});
		}
	});
}

// Export for use in other modules
advanced_projects.check_wizard_status = check_wizard_status;
advanced_projects.show_methodology_wizard = show_methodology_wizard;
