import { useState } from "react";
import axios from "axios";

export default function App() {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [selectedSymptoms, setSelectedSymptoms] = useState([]);
  const [notes, setNotes] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [palmFile, setPalmFile] = useState(null);
  const [palmPreview, setPalmPreview] = useState(null);

  const [eyeFile, setEyeFile] = useState(null);
  const [eyePreview, setEyePreview] = useState(null);

  const symptoms = [
    "Fatigue",
    "Weakness",
    "Pale Skin",
    "Dizziness",
    "Shortness of Breath",
    "Headache",
    "Cold Hands/Feet",
    "Chest Pain",
    "Irregular Heartbeat",
    "Rapid Heart Rate",
    "Brittle Nails",
    "Loss of Appetite",
    "Difficulty Concentrating",
    "Lightheadedness"
  ];

  const toggleSymptom = (symptom) => {
    setSelectedSymptoms((prev) =>
      prev.includes(symptom)
        ? prev.filter((s) => s !== symptom)
        : [...prev, symptom]
    );
  };

  const handleFile = (e) => {
    const f = e.target.files[0];
    if (!f) return;

    if (!["image/jpeg", "image/png"].includes(f.type)) {
      alert("Only JPG and PNG files are allowed");
      return;
    }

    setFile(f);
    setPreview(URL.createObjectURL(f));
  };

  const handleSubmit = async () => {
    if (!eyeFile || selectedSymptoms.length === 0) return;

    const formData = new FormData();
    formData.append("palm", palmFile);
    formData.append("eye", eyeFile);

    selectedSymptoms.forEach((symptom) => {
      formData.append("symptoms", symptom);
    });

    try {
      setLoading(true);

      const res = await axios.post(
        "http://127.0.0.1:8000/predict",
        formData
      );

      setResult(res.data);
    } catch (err) {
      console.error(err);
      alert("Something went wrong. Check backend.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-white via-red-50 to-red-100">

      {/* HERO */}
      <div className="px-10 py-16 max-w-6xl mx-auto">
        <h1 className="text-5xl font-bold text-gray-900 leading-tight">
          AI-Powered <span className="text-red-600">Anemia Detection</span>
        </h1>
        <p className="mt-4 text-gray-600 max-w-xl">
          Non-invasive screening using image analysis and symptom input.
        </p>
      </div>

      {/* STATS */}
      <div className="grid md:grid-cols-3 gap-6 px-10 max-w-6xl mx-auto">
        <div className="bg-white p-6 rounded-2xl shadow">
          <h2 className="text-xl font-bold text-red-600">1.6B+</h2>
          <p className="text-gray-500 text-sm">
            People affected globally
          </p>
        </div>

        <div className="bg-white p-6 rounded-2xl shadow">
          <h2 className="text-xl font-bold text-red-600">Multi-Input AI</h2>
          <p className="text-gray-500 text-sm">
            Image + symptom-based screening
          </p>
        </div>

        <div className="bg-white p-6 rounded-2xl shadow">
          <h2 className="text-xl font-bold text-red-600">Instant Output</h2>
          <p className="text-gray-500 text-sm">
            Risk estimate in seconds
          </p>
        </div>
      </div>

      {/* MAIN PANEL */}
      <div className="mt-12 px-10 max-w-6xl mx-auto">
        <div className="bg-white p-10 rounded-3xl shadow-xl border border-gray-100">

          <h2 className="text-2xl font-semibold mb-6">
            Analyze Health Risk
          </h2>

          {/* STEP 1: UPLOAD */}
          {/* STEP 1: IMAGE INPUTS */}
          <div className="mb-10">
            <p className="text-sm font-medium text-gray-700 mb-4">
              Upload Required Images
            </p>

            <div className="grid md:grid-cols-2 gap-6">

              {/* PALM */}
              <div>
                <p className="text-xs font-medium text-gray-600 mb-2">
                  Palm Image *
                </p>

                <label className="border-2 border-dashed rounded-xl p-6 text-center cursor-pointer hover:border-red-400 block bg-gray-50">
                  <input
                    type="file"
                    className="hidden"
                    accept="image/png, image/jpeg"
                    onChange={(e) => {
                      const f = e.target.files[0];
                      if (!f) return;
                      setPalmFile(f);
                      setPalmPreview(URL.createObjectURL(f));
                    }}
                  />

                  {palmFile ? (
                    <p className="text-green-600 text-sm">{palmFile.name}</p>
                  ) : (
                    <p className="text-gray-400 text-xs">
                      Clear palm photo in natural light
                    </p>
                  )}
                </label>

                {palmPreview && (
                  <img src={palmPreview} className="mt-3 rounded-lg h-32 w-full object-cover" />
                )}
              </div>

              {/* EYELID */}
              <div>
                <p className="text-xs font-medium text-gray-600 mb-2">
                  Lower Eyelid Image *
                </p>

                <label className="border-2 border-dashed rounded-xl p-6 text-center cursor-pointer hover:border-red-400 block bg-gray-50">
                  <input
                    type="file"
                    className="hidden"
                    accept="image/png, image/jpeg"
                    onChange={(e) => {
                      const f = e.target.files[0];
                      if (!f) return;
                      setEyeFile(f);
                      setEyePreview(URL.createObjectURL(f));
                    }}
                  />

                  {eyeFile ? (
                    <p className="text-green-600 text-sm">{eyeFile.name}</p>
                  ) : (
                    <p className="text-gray-400 text-xs">
                      Pull down eyelid, capture inner color
                    </p>
                  )}
                </label>

                {eyePreview && (
                  <img src={eyePreview} className="mt-3 rounded-lg h-32 w-full object-cover" />
                )}
              </div>

            </div>

            {/* GUIDELINES */}
            <div className="mt-4 text-xs text-gray-500">
              Use natural lighting. Avoid shadows, filters, or blurry images.
            </div>

          </div>

          {/* STEP 2: SYMPTOMS */}
          <div className="mb-8">
            <p className="text-sm font-medium text-gray-700 mb-2">
              Select Symptoms <span className="text-red-500">*</span>
            </p>

            <div className="flex flex-wrap gap-2">
              {symptoms.map((symptom) => (
                <button
                  key={symptom}
                  onClick={() => toggleSymptom(symptom)}
                  className={`px-3 py-1 rounded-full text-sm border transition 
            ${selectedSymptoms.includes(symptom)
                      ? "bg-red-500 text-white border-red-500"
                      : "text-gray-600 border-gray-300 hover:border-red-300"
                    }`}
                >
                  {symptom}
                </button>
              ))}
            </div>

            {selectedSymptoms.length === 0 && (
              <p className="text-xs text-red-400 mt-2">
                Select at least one symptom
              </p>
            )}
          </div>

          {/* STEP 3: TEXT INPUT */}
          <div className="mb-8">
            <p className="text-sm font-medium text-gray-700 mb-2">
              Additional Details (optional)
            </p>

            <textarea
              placeholder="Describe how you're feeling..."
              className="w-full border rounded-xl p-3 text-sm focus:ring-2 focus:ring-red-300"
              value={notes}
              onChange={(e) => setNotes(e.target.value)}
            />

            <p className="text-xs text-gray-500 mt-1">
              Helps improve AI estimation accuracy
            </p>
          </div>

          {/* BUTTON */}
          <button
            disabled={
              !palmFile ||
              !eyeFile ||
              selectedSymptoms.length === 0 ||
              loading
            }
            onClick={handleSubmit}
            className={`w-full py-3 rounded-xl text-white font-medium transition 
    ${palmFile && eyeFile && selectedSymptoms.length > 0
                ? "bg-red-500 hover:bg-red-600"
                : "bg-gray-300 cursor-not-allowed"
              }`}
          >
            {loading ? "Analyzing..." : "Analyze Health Risk"}
          </button>

          {/* RESULT */}
          {result && (
            <div className="mt-10 flex justify-center">

              <div className="w-full max-w-3xl bg-white rounded-3xl shadow-2xl border border-gray-100 p-8 transition-all">

                {/* HEADER */}
                <div className="text-center mb-6">
                  <h2 className="text-2xl font-bold text-gray-900">
                    {result.risk} Risk Assessment
                  </h2>
                  <p className="text-gray-500 mt-1">
                    Confidence: {result.confidence}%
                  </p>
                </div>

                {/* HEATMAP */}
                {result.heatmap && (
                  <div className="flex justify-center mb-6">
                    <div className="bg-gray-50 p-4 rounded-2xl shadow-inner">
                      <img
                        src={result.heatmap}
                        alt="GradCAM"
                        className="rounded-xl w-64 h-64 object-cover"
                      />
                      <p className="text-xs text-gray-400 mt-2 text-center">
                        AI Focus Area (Grad-CAM)
                      </p>
                    </div>
                  </div>
                )}

                {/* ANALYSIS */}
                <div className="bg-gray-50 p-5 rounded-xl">
                  <h3 className="font-semibold text-gray-800 mb-2">Analysis</h3>

                  <ul className="text-gray-600 text-sm space-y-1">
                    {result.explanation.map((item, i) => (
                      <li key={i}>• {item}</li>
                    ))}
                  </ul>
                </div>

              </div>
            </div>
          )}
          {result.report && (
            <a
              href={result.report}
              target="_blank"
              rel="noopener noreferrer"
              className="mt-6 block text-center bg-black text-white py-3 rounded-xl hover:bg-gray-800 transition"
            >
              Download Full Report (PDF)
            </a>
          )}

        </div>
      </div>

      {/* FOOTER */}
      <div className="text-center text-xs text-gray-500 mt-12 pb-6">
        Screening tool only. Not a clinical diagnosis.
      </div>

    </div>
  );
}