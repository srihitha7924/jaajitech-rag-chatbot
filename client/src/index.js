import React from 'react';
import ReactDOM from 'react-dom/client';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Header from './components/Header';
import Login from './components/Login';
import Feedback from './components/Feedback';
import Register from './components/Register';
import './index.css';

const root = document.getElementById('root'); //root id from index.html
const VirtualRoot = ReactDOM.createRoot(root); //virtual Root (V DOM)
VirtualRoot.render(
  <Router>
    <div>
      <Header />
      <h1 className="text-red-700 text-3xl">Hello World</h1>
      <Routes>
        <Route path="/Login" element={<Login />} />
        <Route path="/Register" element={<Register />} />
        <Route path="/Feedback" element={<Feedback />} />
      </Routes>
    </div>
  </Router>
);

 