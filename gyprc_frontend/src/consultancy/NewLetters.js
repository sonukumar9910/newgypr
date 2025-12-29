import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import gyprcLogo from '../assets/gallery/gyprc.png';
import teacherCoolLogo from '../assets/gallery/tt.webp';
import equipmedyLogo from '../assets/gallery/EQUIPMEDY.png';

const NewLetters = () => {
  const [selectedCompany, setSelectedCompany] = useState(null);
  const [showModal, setShowModal] = useState(false);
  const navigate = useNavigate();

  const companies = [
    { name: 'GYPRC', logo: gyprcLogo, description: 'Leading in professional services' },
    { name: 'TeacherCool', logo: teacherCoolLogo, description: 'Innovative educational solutions' },
    { name: 'Equipmedy', logo: equipmedyLogo, description: 'Advanced medical equipment' },
  ];

  const letterOptions = [
    { name: 'Offer Letter', path: '/consultancy/offer-letter' },
    { name: 'Relieving Letter', path: '/consultancy/relieving-letter' },
    { name: 'Experience Letter', path: '/consultancy/experience-letter' }
  ];

  const handleCreateLetter = (company) => {
    setSelectedCompany(company);
    setShowModal(true);
  };

  const handleLetterSelect = (letterPath) => {
    navigate(letterPath);
    setShowModal(false);
  };

  return (
    <div className="p-6 bg-gray-50 min-h-screen">
      <h1 className="text-3xl font-bold mb-8 text-center text-gray-800">New Letters</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-6xl mx-auto">
        {companies.map((company, index) => (
          <div key={index} className="bg-white shadow-lg rounded-xl p-6 flex flex-col items-center transform hover:scale-105 transition-transform duration-300 hover:shadow-xl border border-gray-200">
            <img src={company.logo} alt={`${company.name} logo`} className="w-24 h-24 mb-4 rounded-full border-4 border-blue-100" />
            <h2 className="text-xl font-semibold text-gray-800 mb-2">{company.name}</h2>
            <p className="text-gray-600 text-center mb-4">{company.description}</p>
            <button 
              onClick={() => handleCreateLetter(company)}
              className="bg-blue-500 hover:bg-blue-600 text-white font-medium py-2 px-4 rounded-lg transition-colors duration-200"
            >
              Create Letter
            </button>
          </div>
        ))}
      </div>

      {/* Modal */}
      {showModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 max-w-md w-full mx-4">
            <h2 className="text-2xl font-bold mb-4 text-center">Select Letter Type for {selectedCompany?.name}</h2>
            <div className="space-y-3">
              {letterOptions.map((option, index) => (
                <button
                  key={index}
                  onClick={() => handleLetterSelect(option.path)}
                  className="w-full bg-green-500 hover:bg-green-600 text-white font-medium py-3 px-4 rounded-lg transition-colors duration-200"
                >
                  {option.name}
                </button>
              ))}
            </div>
            <button
              onClick={() => setShowModal(false)}
              className="mt-4 w-full bg-gray-500 hover:bg-gray-600 text-white font-medium py-2 px-4 rounded-lg transition-colors duration-200"
            >
              Cancel
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

export default NewLetters;