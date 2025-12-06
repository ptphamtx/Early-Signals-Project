# Cybersecurity & Networking (CN)  
## Early Signals — Data Privacy, Governance & Secure Architecture  

This evolution addresses how sensitive student-level data must be protected, stored, accessed, and transmitted in compliance with cybersecurity and FERPA requirements.

---

## 1. Data Privacy & FERPA Compliance

The final deliverable identifies:

### **FERPA-Protected Data**
- GPA  
- Attendance  
- Student ID  
- Demographics tied to academic records  
- Financial status (debtor, scholarship)  

### **Privacy Risks**
- Re-identification inside small demographic groups  
- Over-interpretation of demographic risk indicators  
- Unauthorized dashboard access  

### **Mitigations**
- Anonymization  
- Suppression of small-n subgroup statistics  
- Audit trails  

---

## 2. Secure System Architecture

The final architecture implements:

- Encryption at rest and in transit (TLS/SSL)  
- Secure credential management  
- Role-based access control (advisors vs IT vs admin)  
- Segmented network layers for model, storage, and dashboard access  

---

## 3. Threat Model & Controls

### **Potential Threats**
- Insider misuse  
- Exposure of exported CSVs  
- Unauthorized dashboard access  
- Bias amplification in automated predictions  

### **Security Controls**
- MFA authentication  
- Activity logging  
- Principle of least privilege  
- Secure API endpoints  
- Governance for ML model fairness  

---

## 4. Ethical Use of Predictive Analytics

Final considerations include:

- Avoiding discriminatory profiling  
- Ensuring transparency in predictive indicators  
- Regular fairness audits of model outputs  
- Including advisors in the interpretability process  

---

