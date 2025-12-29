import React, { useState, useRef } from 'react';
import html2pdf from 'html2pdf.js';
import letterheadPdf from '../assets/Letterheads/GYPRC/GYPRC-offer.pdf';

const OfferLetter = () => {
  const letterRef = useRef();

  const [formData, setFormData] = useState({
    name: '',
    addressLine1: '',
    addressLine2: '',
    addressLine3: '',
    designation: '',
    annualStipend: '',
    joiningDate: '',
    joiningTime: ''
  });

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const generatePDF = () => {
    html2pdf()
      .set({
        filename: `GYPRC_Offer_Letter_${formData.name || 'Candidate'}.pdf`,
        margin: 0,
        pagebreak: { mode: 'avoid-all' }, // 🔥 PREVENT PAGE 2
        html2canvas: {
          scale: 2,
          useCORS: true
        },
        jsPDF: {
          unit: 'mm',
          format: 'a4',
          orientation: 'portrait'
        }
      })
      .from(letterRef.current)
      .save();
  };

  return (
    <div className="p-6 bg-gray-100 min-h-screen">
      <h1 className="text-2xl font-bold text-center mb-6">GYPRC Offer Letter</h1>

      {/* FORM */}
      <div className="max-w-4xl mx-auto bg-white p-6 rounded shadow mb-6">
        {[
          ['name', 'Name'],
          ['addressLine1', 'Address Line 1'],
          ['addressLine2', 'Address Line 2'],
          ['addressLine3', 'Address Line 3'],
          ['designation', 'Designation'],
          ['annualStipend', 'Annual Stipend (in words)']
        ].map(([key, label]) => (
          <div key={key} className="mb-3">
            <label className="block text-sm font-medium">{label}</label>
            <input
              name={key}
              value={formData[key]}
              onChange={handleInputChange}
              className="w-full border px-3 py-2 rounded"
            />
          </div>
        ))}

        <div className="grid grid-cols-2 gap-4">
          <input type="date" name="joiningDate" onChange={handleInputChange} className="border px-3 py-2 rounded" />
          <input type="time" name="joiningTime" onChange={handleInputChange} className="border px-3 py-2 rounded" />
        </div>

        <button
          onClick={generatePDF}
          className="mt-4 w-full bg-blue-600 text-white py-2 rounded"
        >
          Generate PDF
        </button>
      </div>

      {/* ================= PDF PAGE 1 ONLY ================= */}
      <div
        ref={letterRef}
        style={{
          width: '210mm',
          height: '297mm',
          backgroundImage: `url(${letterheadPdf})`,
          backgroundSize: 'cover',
          backgroundRepeat: 'no-repeat',
          position: 'relative',
          overflow: 'hidden', // 🔥 BLOCK OVERFLOW
          fontSize: '12px'
        }}
      >
        <div style={{
          padding: '110px 55px 70px 55px',
          height: '100%',
          boxSizing: 'border-box'
        }}>

          <h2 style={{ textAlign: 'center', fontWeight: 'bold', marginBottom: '12px' }}>
            Offer of Employment
          </h2>

          <p><strong>To</strong></p>
          <p>{formData.name || '<Name>'}</p>
          <p>{formData.addressLine1 || '<Address line 1>'}</p>
          <p>{formData.addressLine2 || '<Address line 2>'}</p>
          <p>{formData.addressLine3 || '<Address line 3>'}</p>

          <p style={{ marginTop: '10px' }}>Dear {formData.name || '<Name>'},</p>

          <p>
            We are pleased to offer you the position of <strong>{formData.designation || '<Designation>'}</strong> at
            GYPR Pvt. Ltd. Your annual stipend will be INR <strong>{formData.annualStipend || '<Annual stipend>'}</strong> (Gross).
            Please report on {formData.joiningDate || '<Date>'} at {formData.joiningTime || '<Time>'} IST.
            Duration of this internship or probation period is 6 months (180 days).
          </p>

          <p>Please bring originals and photocopies of the following documents:</p>

          <ul style={{ paddingLeft: '18px', marginTop: '6px' }}>
            <li>Education certificates & mark sheets</li>
            <li>Relieving / resignation letter (if applicable)</li>
            <li>Offer / appointment letter & last 3 months salary slips</li>
            <li>Identity proof (Aadhaar / PAN / Passport etc.)</li>
            <li>Passport size photographs</li>
          </ul>

          <p>
            Joining form attached. Submit it along with above documents.
          </p>

          <p>
            Employment is subject to a probationary period of 6 months.
            Company may terminate employment at any time during this period.
          </p>

          <p><strong>* All documents are mandatory at the time of joining.</strong></p>

          <p><strong>Acknowledgment and Acceptance</strong></p>
          <p>I have read, understood and accept the terms of this offer letter.</p>

          <div style={{ marginTop: '30px', display: 'flex', justifyContent: 'space-between' }}>
            <div>
              Regards,<br />
              <strong>Talent Acquisition – GYPR Team</strong>
            </div>
            <div>
              Signature: ___________<br />
              Date: ___________
            </div>
          </div>

        </div>
      </div>
    </div>
  );
};

export default OfferLetter;
