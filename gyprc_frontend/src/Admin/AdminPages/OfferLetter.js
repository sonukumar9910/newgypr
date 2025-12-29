import React, { useState, useRef } from 'react';
import html2pdf from 'html2pdf.js';
import letterheadPdf from '../../assets/Letterheads/GYPRC/GYPRC-offer.pdf';

const OfferLetter = () => {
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
  const letterRef = useRef();

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const generatePDF = () => {
    const element = letterRef.current;
    const opt = {
      margin: 0,
      filename: `GYPRC_Offer_Letter_${formData.name || 'Candidate'}.pdf`,
      image: { type: 'jpeg', quality: 0.98 },
      html2canvas: { 
        scale: 2, 
        useCORS: true,
        width: 794, // A4 width in pixels at 96 DPI
        height: 1123 // A4 height in pixels at 96 DPI
      },
      jsPDF: { 
        unit: 'mm', 
        format: 'a4', 
        orientation: 'portrait',
        compress: true
      }
    };

    html2pdf().set(opt).from(element).save();
  };

  return (
    <div className="p-6 bg-gray-50 min-h-screen">
      <h1 className="text-3xl font-bold mb-8 text-center text-gray-800">GYPRC Offer Letter</h1>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 max-w-7xl mx-auto">
        {/* Form Section */}
        <div className="bg-white p-6 rounded-lg shadow-lg">
          <h2 className="text-xl font-semibold mb-6 text-gray-800">Enter Details</h2>
          
          <form className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Name</label>
              <input
                type="text"
                name="name"
                value={formData.name}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="Enter full name"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Address Line 1</label>
              <input
                type="text"
                name="addressLine1"
                value={formData.addressLine1}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="Street address"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Address Line 2</label>
              <input
                type="text"
                name="addressLine2"
                value={formData.addressLine2}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="City, State"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Address Line 3</label>
              <input
                type="text"
                name="addressLine3"
                value={formData.addressLine3}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="Country, PIN"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Designation</label>
              <input
                type="text"
                name="designation"
                value={formData.designation}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="Job position"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Annual Stipend (in words)</label>
              <input
                type="text"
                name="annualStipend"
                value={formData.annualStipend}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="e.g., Five Lakhs Rupees Only"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Joining Date</label>
              <input
                type="date"
                name="joiningDate"
                value={formData.joiningDate}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Joining Time (IST)</label>
              <input
                type="time"
                name="joiningTime"
                value={formData.joiningTime}
                onChange={handleInputChange}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <button
              type="button"
              onClick={generatePDF}
              className="w-full bg-blue-500 hover:bg-blue-600 text-white font-medium py-2 px-4 rounded-lg transition-colors duration-200 mt-6"
            >
              Generate PDF Letter
            </button>
          </form>
        </div>

        {/* Preview Section */}
        <div className="bg-white p-6 rounded-lg shadow-lg">
          <h2 className="text-xl font-semibold mb-6 text-gray-800">Letter Preview</h2>
          
          <div className="border border-gray-300 rounded-lg overflow-hidden">
            {/* PDF Letterhead */}
            <iframe
              src={letterheadPdf}
              className="w-full h-96 border-0"
              title="GYPRC Letterhead"
            />
            
            {/* Overlay with form data - positioned for display */}
            <div className="p-6 bg-white bg-opacity-95 relative -mt-20 mx-4 rounded-lg shadow-lg text-sm leading-relaxed" style={{marginTop: '-80px'}}>
              <div className="text-center font-bold text-lg mb-6">Offer of Employment</div>
              
              <div className="mb-6">
                <div className="font-semibold">To</div>
                <div>{formData.name || '[Name]'}</div>
                <div>{formData.addressLine1 || '[Address Line 1]'}</div>
                <div>{formData.addressLine2 || '[Address Line 2]'}</div>
                <div>{formData.addressLine3 || '[Address Line 3]'}</div>
              </div>

              <div className="mb-6">
                <div>Dear {formData.name || '[Name]'}</div>
              </div>

              <div className="mb-6">
                <p>We are pleased to offer you the position of <strong>{formData.designation || '[Designation]'}</strong> at GYPR Pvt. Ltd. Your annual stipend will be INR <strong>{formData.annualStipend || '[Annual stipend (in words)]'}</strong> (Gross). Please report (login) on the joining date <strong>{formData.joiningDate || '[Date (Day)]'}</strong> at Time <strong>{formData.joiningTime || '[XX]'}</strong> IST. Duration of this internship or probation period is 6 months (180 days).</p>
              </div>

              <div className="mb-6">
                <p>Please note that it is important to be on time to complete the joining formalities, and you are required to bring the originals and a set of photocopies of the following documents on the day of your joining:</p>
                
                <ul className="list-disc list-inside ml-4 mt-2 space-y-1">
                  <li>Education degree certificate and all year mark sheets starting secondary to the highest degree attained. Should include both front and back sides of certificate.</li>
                  <li>Relieving letter or resignation acceptance letter from your most recent employer.</li>
                  <li>Offer letter or appointment letter, last 3 months' salary slips or bank statement. Also include your employee number/code with your previous employer(s).</li>
                  <li>Proof of identity. Bring one of the following documents: passport, driving license, voter's identification card, PAN card, Aadhaar card, or credit card with photograph.</li>
                  <li>Passport size color photographs.</li>
                </ul>
                
                <p className="mt-4">Joining form attached. You need to fill it and send it back along with the documents mentioned above.</p>
              </div>

              <div className="mb-6">
                <p>Your initial employment will be subject to a probationary period of 6 months. During this time, the company has full rights to terminate the employment relationship at any time, for any reason, with or without cause or notice. This also applies if you join us as an intern.</p>
              </div>

              <div className="mb-6">
                <p>Please note that all the above documents are mandatory at the time of joining.</p>
              </div>

              <div className="mb-6">
                <div className="font-semibold">Acknowledgment and Acceptance</div>
                <p>I have read, understood, and accept the terms and conditions of this offer letter.</p>
              </div>

              <div className="mb-6">
                <p>Regards,</p>
                <p>Talent Acquisition – GYPR Team</p>
              </div>

            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default OfferLetter;