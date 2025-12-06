// Copyright (c) 2025, Aurevia and contributors
// For license information, please see license.txt

frappe.ui.form.on('AP Risk Register', {
	refresh: function(frm) {
		// Auto-calculate risk score and level on load
		if (frm.doc.probability && frm.doc.impact) {
			calculate_risk_score(frm);
		}
	},
	
	probability: function(frm) {
		calculate_risk_score(frm);
	},
	
	impact: function(frm) {
		calculate_risk_score(frm);
	}
});

function calculate_risk_score(frm) {
	// Extract numeric values from "1-Very Low" format
	let prob = parseInt(frm.doc.probability ? frm.doc.probability.split('-')[0] : 0);
	let imp = parseInt(frm.doc.impact ? frm.doc.impact.split('-')[0] : 0);
	
	// Calculate risk score (Probability × Impact)
	let score = prob * imp;
	frm.set_value('risk_score', score);
	
	// Determine risk level based on score
	let level = 'Low';
	if (score >= 20) {
		level = 'Critical';  // 20-25
	} else if (score >= 12) {
		level = 'High';      // 12-19
	} else if (score >= 6) {
		level = 'Medium';    // 6-11
	} else {
		level = 'Low';       // 1-5
	}
	
	frm.set_value('risk_level', level);
}
