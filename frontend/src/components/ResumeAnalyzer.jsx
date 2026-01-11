import React, { useState } from "react";
import axios from "axios";

const ResumeAnalyzer = () => {
  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    if (!resume || !jobDescription) {
      alert("Please upload resume and enter job description");
      return;
    }

    const formData = new FormData();
    formData.append("resume", resume);
    formData.append("job_description", jobDescription);

    try {
      setLoading(true);
      const response = await axios.post(
        "http://127.0.0.1:8000/api/analyze",
        formData
      );
      setResult(response.data);
    } catch (error) {
      alert("Error analyzing resume");
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h2>AI Resume Scanner</h2>

      <input
        type="file"
        accept=".pdf,.docx"
        onChange={(e) => setResume(e.target.files[0])}
      />
      <br /><br />

      <textarea
        rows="6"
        cols="60"
        placeholder="Paste Job Description here..."
        value={jobDescription}
        onChange={(e) => setJobDescription(e.target.value)}
      />
      <br /><br />

      <button onClick={handleSubmit}>
        {loading ? "Analyzing..." : "Analyze Resume"}
      </button>

      {result && (
        <div style={{ marginTop: "30px" }}>
          <h3>Match Score: {result.analysis_result.match_score}%</h3>

          <h4>Matched Skills</h4>
          <ul>
            {result.analysis_result.matched_skills.map((skill, i) => (
              <li key={i}>{skill}</li>
            ))}
          </ul>

          <h4>Missing Skills</h4>
          <ul>
            {result.analysis_result.missing_skills.map((skill, i) => (
              <li key={i}>{skill}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default ResumeAnalyzer;
