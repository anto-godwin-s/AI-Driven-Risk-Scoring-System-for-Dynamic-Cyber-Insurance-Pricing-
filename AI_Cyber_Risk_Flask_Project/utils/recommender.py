"""
Generate intelligent security recommendations based on risk assessment
"""

def generate_recommendations(company_data, risk_score):
    """
    Generate personalized security recommendations
    
    Args:
        company_data: Dictionary containing company security metrics
        risk_score: Calculated risk score (0-100)
    
    Returns:
        List of recommendation dictionaries with priority levels
    """
    recommendations = []
    
    # Critical Priority Recommendations (Risk Score > 70)
    if risk_score > 70:
        recommendations.append({
            'priority': 'CRITICAL',
            'title': 'Immediate Security Audit Required',
            'description': 'Your organization has a high-risk profile. Conduct an immediate comprehensive security audit.',
            'impact': 'High',
            'effort': 'High',
            'estimated_risk_reduction': 15
        })
    
    # MFA Recommendations
    if not company_data.get('mfa_enabled'):
        recommendations.append({
            'priority': 'HIGH',
            'title': 'Enable Multi-Factor Authentication (MFA)',
            'description': 'Implement MFA for all user accounts, especially privileged accounts. This significantly reduces unauthorized access risk.',
            'impact': 'High',
            'effort': 'Medium',
            'estimated_risk_reduction': 12,
            'implementation_steps': [
                'Choose MFA solution (Google Authenticator, Duo, etc.)',
                'Deploy MFA for admin accounts first',
                'Roll out to all users within 30 days',
                'Enforce MFA policy'
            ]
        })
    
    # Security Training Recommendations
    if not company_data.get('security_training'):
        recommendations.append({
            'priority': 'HIGH',
            'title': 'Implement Security Awareness Training',
            'description': 'Conduct regular security awareness training for all employees. Include phishing simulations and best practices.',
            'impact': 'Medium',
            'effort': 'Medium',
            'estimated_risk_reduction': 10,
            'implementation_steps': [
                'Select training platform (KnowBe4, SANS, etc.)',
                'Create quarterly training schedule',
                'Run monthly phishing simulations',
                'Track completion rates'
            ]
        })
    
    # Incident Response Plan
    if not company_data.get('incident_response_plan'):
        recommendations.append({
            'priority': 'HIGH',
            'title': 'Develop Incident Response Plan',
            'description': 'Create and document a comprehensive incident response plan. Test it regularly through tabletop exercises.',
            'impact': 'High',
            'effort': 'High',
            'estimated_risk_reduction': 15,
            'implementation_steps': [
                'Form incident response team',
                'Document response procedures',
                'Define communication protocols',
                'Conduct quarterly IR drills'
            ]
        })
    
    # Data Encryption
    if not company_data.get('data_encryption'):
        recommendations.append({
            'priority': 'HIGH',
            'title': 'Implement Data Encryption',
            'description': 'Encrypt sensitive data at rest and in transit. Use AES-256 for data at rest and TLS 1.3 for data in transit.',
            'impact': 'High',
            'effort': 'Medium',
            'estimated_risk_reduction': 13,
            'implementation_steps': [
                'Identify sensitive data locations',
                'Deploy encryption solutions',
                'Implement key management system',
                'Monitor encryption compliance'
            ]
        })
    
    # Regular Backups
    if not company_data.get('regular_backups'):
        recommendations.append({
            'priority': 'MEDIUM',
            'title': 'Establish Regular Backup Strategy',
            'description': 'Implement automated daily backups with offsite storage. Follow 3-2-1 backup rule.',
            'impact': 'Medium',
            'effort': 'Low',
            'estimated_risk_reduction': 8,
            'implementation_steps': [
                'Choose backup solution',
                'Configure automated daily backups',
                'Store backups offsite/cloud',
                'Test restoration monthly'
            ]
        })
    
    # Vulnerability Management
    critical_vulns = company_data.get('critical_vulnerabilities', 0)
    if critical_vulns > 5:
        recommendations.append({
            'priority': 'CRITICAL',
            'title': 'Address Critical Vulnerabilities Immediately',
            'description': f'You have {critical_vulns} critical vulnerabilities. Patch these within 24-48 hours.',
            'impact': 'High',
            'effort': 'Medium',
            'estimated_risk_reduction': 20,
            'implementation_steps': [
                'Prioritize by CVSS score',
                'Patch critical systems first',
                'Test patches in staging environment',
                'Deploy to production'
            ]
        })
    
    high_vulns = company_data.get('high_vulnerabilities', 0)
    if high_vulns > 10:
        recommendations.append({
            'priority': 'HIGH',
            'title': 'Reduce High-Severity Vulnerabilities',
            'description': f'You have {high_vulns} high-severity vulnerabilities. Create a remediation plan.',
            'impact': 'High',
            'effort': 'Medium',
            'estimated_risk_reduction': 15
        })
    
    # Patch Management
    patch_days = company_data.get('patch_frequency_days', 30)
    if patch_days > 30:
        recommendations.append({
            'priority': 'MEDIUM',
            'title': 'Improve Patch Management Cadence',
            'description': f'Your patch frequency is {patch_days} days. Reduce this to 14-30 days for better security.',
            'impact': 'Medium',
            'effort': 'Low',
            'estimated_risk_reduction': 8,
            'implementation_steps': [
                'Implement automated patch management',
                'Create monthly patching schedule',
                'Test patches before deployment',
                'Monitor patch compliance'
            ]
        })
    
    # Past Incidents
    past_incidents = company_data.get('past_incidents', 0)
    if past_incidents > 2:
        recommendations.append({
            'priority': 'HIGH',
            'title': 'Strengthen Security Controls',
            'description': f'You have experienced {past_incidents} security incidents. Conduct root cause analysis and implement preventive controls.',
            'impact': 'High',
            'effort': 'High',
            'estimated_risk_reduction': 18,
            'implementation_steps': [
                'Perform incident post-mortems',
                'Identify security gaps',
                'Implement compensating controls',
                'Enhance monitoring and detection'
            ]
        })
    
    # Data Breach
    if company_data.get('data_breach_occurred'):
        recommendations.append({
            'priority': 'CRITICAL',
            'title': 'Post-Breach Security Hardening',
            'description': 'Having experienced a data breach, implement comprehensive security improvements.',
            'impact': 'High',
            'effort': 'High',
            'estimated_risk_reduction': 25,
            'implementation_steps': [
                'Complete forensic investigation',
                'Reset all credentials',
                'Implement DLP solutions',
                'Enhance access controls',
                'Deploy advanced threat detection'
            ]
        })
    
    # Ransomware
    if company_data.get('ransomware_attack'):
        recommendations.append({
            'priority': 'CRITICAL',
            'title': 'Ransomware Defense Enhancement',
            'description': 'Strengthen defenses against ransomware with endpoint protection and network segmentation.',
            'impact': 'High',
            'effort': 'High',
            'estimated_risk_reduction': 22,
            'implementation_steps': [
                'Deploy EDR/XDR solutions',
                'Implement network segmentation',
                'Enable email filtering',
                'Train users on ransomware awareness'
            ]
        })
    
    # Certification Recommendations
    if not company_data.get('iso27001_certified'):
        recommendations.append({
            'priority': 'MEDIUM',
            'title': 'Pursue ISO 27001 Certification',
            'description': 'Achieve ISO 27001 certification to demonstrate security maturity and reduce insurance premiums by 10-15%.',
            'impact': 'Medium',
            'effort': 'High',
            'estimated_risk_reduction': 10,
            'implementation_steps': [
                'Conduct gap analysis',
                'Implement ISMS framework',
                'Document policies and procedures',
                'Schedule certification audit'
            ]
        })
    
    if not company_data.get('soc2_certified'):
        recommendations.append({
            'priority': 'MEDIUM',
            'title': 'Pursue SOC 2 Type II Certification',
            'description': 'Achieve SOC 2 compliance to meet customer requirements and improve security posture.',
            'impact': 'Medium',
            'effort': 'High',
            'estimated_risk_reduction': 8,
            'implementation_steps': [
                'Define scope (Type I or Type II)',
                'Engage auditing firm',
                'Implement controls',
                'Complete audit process'
            ]
        })
    
    # Sort recommendations by priority
    priority_order = {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3}
    recommendations.sort(key=lambda x: priority_order.get(x['priority'], 4))
    
    return recommendations

def calculate_potential_improvement(recommendations):
    """
    Calculate potential risk score improvement from recommendations
    
    Args:
        recommendations: List of recommendation dictionaries
    
    Returns:
        Total potential risk reduction
    """
    total_reduction = sum(
        rec.get('estimated_risk_reduction', 0) 
        for rec in recommendations
    )
    
    # Cap at reasonable maximum
    return min(total_reduction, 50)
