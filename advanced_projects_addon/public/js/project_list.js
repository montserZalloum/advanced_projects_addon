/**
 * Project List View Override
 * Enhances project list with methodology indicators
 */

frappe.listview_settings['Project'] = {
	add_fields: ["enable_advanced_pm", "project_methodology", "project_phase_pmi"],
	
	onload: function(listview) {
		// Add filter for methodology
		listview.page.add_field({
			fieldname: "project_methodology",
			label: __("Methodology"),
			fieldtype: "Select",
			options: ["", "Agile", "Waterfall", "Lean", "Hybrid"],
			change: function() {
				listview.refresh();
			}
		});
	},
	
	get_indicator: function(doc) {
		// Add methodology indicator
		if (doc.enable_advanced_pm && doc.project_methodology) {
			let color = 'blue';
			if (doc.project_methodology === 'Agile') color = 'green';
			else if (doc.project_methodology === 'Waterfall') color = 'blue';
			else if (doc.project_methodology === 'Lean') color = 'orange';
			else if (doc.project_methodology === 'Hybrid') color = 'purple';
			
			return [__(doc.project_methodology), color, "project_methodology,=," + doc.project_methodology];
		}
		
		// Default indicator based on status
		if (doc.status === "Open") {
			return [__("Open"), "orange", "status,=,Open"];
		} else if (doc.status === "Completed") {
			return [__("Completed"), "green", "status,=,Completed"];
		} else if (doc.status === "Cancelled") {
			return [__("Cancelled"), "red", "status,=,Cancelled"];
		}
	},
	
	formatters: {
		project_name: function(value, df, doc) {
			let html = value;
			if (doc.enable_advanced_pm && doc.project_methodology) {
				html += ` <span class="badge" style="font-size: 10px; padding: 2px 6px;">${doc.project_methodology}</span>`;
			}
			return html;
		}
	}
};
