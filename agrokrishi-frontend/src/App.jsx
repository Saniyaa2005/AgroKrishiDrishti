import { useEffect, useState } from "react";
import { languages, languageOptions } from "./translations/languages";
import "./App.css";
import { motion } from "framer-motion";
import {
  ArrowRight,
  Sprout,
  ScanLine,
  ShieldCheck,
  Leaf,
  Globe2,
  Menu,
  Sun,
  ChevronDown,
} from "lucide-react";

const API_URL = "https://agrokrishidrishti-api.onrender.com/predict_gradcam";

const supportedCrops = [
  "Bell Pepper",
  "Grapes",
  "Paddy",
  "Potato",
  "Tomato",
];

function formatDiseaseName(name) {
  if (!name) return "Unknown";

  return String(name)
    .replace(/___/g, " - ")
    .replace(/_/g, " ");
}

function formatConfidence(value) {
  if (value === undefined || value === null || value === "") {
    return "Unavailable";
  }

  const number = Number(value);

  if (!Number.isFinite(number)) {
    return "Unavailable";
  }

  const percentage = number <= 1 ? number * 100 : number;

  return `${percentage.toFixed(2)}%`;
}

function getConfidencePercentage(value) {
  const number = Number(value);

  if (!Number.isFinite(number)) return 0;

  return Math.min(
    100,
    Math.max(0, number <= 1 ? number * 100 : number)
  );
}

function App() {
  const [selectedLanguage, setSelectedLanguage] = useState("en");
  const t = languages[selectedLanguage] || languages.en;
  const [showDiagnosis, setShowDiagnosis] = useState(false);
  const [selectedImage, setSelectedImage] = useState(null);
  const [imagePreview, setImagePreview] = useState("");
  const [selectedCrop, setSelectedCrop] = useState("Tomato");
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [predictionResult, setPredictionResult] = useState(null);
  const [analysisError, setAnalysisError] = useState("");
  const [diseaseInfo, setDiseaseInfo] = useState(null);
  const [isDiseaseInfoLoading, setIsDiseaseInfoLoading] = useState(false);
  const [diseaseInfoError, setDiseaseInfoError] = useState("");

  useEffect(() => {
    const predictedClass =
      predictionResult?.prediction || predictionResult?.class_name;

    if (!predictedClass) {
      setDiseaseInfo(null);
      setDiseaseInfoError("");
      setIsDiseaseInfoLoading(false);
      return;
    }

    const controller = new AbortController();

    const loadDiseaseInfo = async () => {
      setIsDiseaseInfoLoading(true);
      setDiseaseInfoError("");

      try {
        const infoResponse = await fetch(
          `https://agrokrishidrishti-api.onrender.com/disease-info/${encodeURIComponent(predictedClass)}?language=${selectedLanguage}`,
          { signal: controller.signal }
        );

        if (!infoResponse.ok) {
          throw new Error("Disease information could not be loaded.");
        }

        const info = await infoResponse.json();
        setDiseaseInfo(info);
      } catch (error) {
        if (error.name !== "AbortError") {
          setDiseaseInfoError(
            error.message || "Disease information unavailable."
          );
        }
      } finally {
        if (!controller.signal.aborted) {
          setIsDiseaseInfoLoading(false);
        }
      }
    };

    loadDiseaseInfo();

    return () => controller.abort();
  }, [predictionResult, selectedLanguage]);


  const handleImageChange = (event) => {
    const file = event.target.files?.[0];

    if (!file) return;

    if (!file.type.startsWith("image/")) {
      setAnalysisError("Please select a valid image file.");
      event.target.value = "";
      return;
    }

    if (imagePreview) {
      URL.revokeObjectURL(imagePreview);
    }

    setSelectedImage(file);
    setImagePreview(URL.createObjectURL(file));
    setPredictionResult(null);
    setAnalysisError("");
  };

  const clearSelectedImage = () => {
    if (imagePreview) {
      URL.revokeObjectURL(imagePreview);
    }

    setSelectedImage(null);
    setImagePreview("");
    setPredictionResult(null);
    setAnalysisError("");
  };

  const analyzeCrop = async () => {
    if (!selectedImage) {
      setAnalysisError("Please upload a crop image first.");
      return;
    }

    setIsAnalyzing(true);
    setAnalysisError("");
    setPredictionResult(null);

    try {
      const formData = new FormData();

      formData.append("file", selectedImage);
      formData.append("selected_crop", selectedCrop);

      const response = await fetch(API_URL, {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error(
          `Analysis failed. Server returned ${response.status}.`
        );
      }

      const result = await response.json();

      if (result.success === false) {
        throw new Error(result.message || "Crop analysis failed.");
      }

      setPredictionResult(result);
      setDiseaseInfo(null);
      setDiseaseInfoError("");

    } catch (error) {
      setAnalysisError(
        error.message || "Analysis failed. Please try again."
      );
    } finally {
      setIsAnalyzing(false);
    }
  };

  if (showDiagnosis) {
    return (
      <div className="website diagnosis-page">
        <nav className="navbar">
          <div className="brand">
            <div className="brand-icon">
              <Sprout size={26} />
            </div>

            <div className="brand-text">
              <span className="brand-name">
                AgroKrishiDrishti
              </span>

              <span className="brand-subtitle">
                SMART AGRICULTURE
              </span>
            </div>
          </div>

          <button
            className="secondary-button"
            onClick={() => setShowDiagnosis(false)}
          >
            <ArrowRight
              size={18}
              style={{ transform: "rotate(180deg)" }}
            />
            Back to Home
          </button>
        </nav>

        <main className="diagnosis-container">
          <h1>AI Crop Doctor</h1>

          <p>
            Upload a clear photo of your crop leaf to begin
            an AI-powered disease analysis.
          </p>

          <div className="upload-box">
            {!imagePreview ? (
              <>
                <ScanLine size={48} />

                <h2>Upload your crop image</h2>

                <p>
                  Choose a photo of a leaf from your device
                  to get started.
                </p>

                <label className="primary-button upload-label">
                  Choose Image

                  <input
                    type="file"
                    accept="image/*"
                    hidden
                    onChange={handleImageChange}
                  />
                </label>
              </>
            ) : (
              <>
                <h2>Image selected</h2>

                <img
                  src={imagePreview}
                  alt="Selected crop leaf"
                  className="image-preview"
                />

                <p>{selectedImage?.name}</p>

                <div className="crop-selector">
                  <label htmlFor="crop-select">
                    Select Crop
                  </label>

                  <select
                    id="crop-select"
                    value={selectedCrop}
                    onChange={(event) => {
                      setSelectedCrop(event.target.value);
                      setPredictionResult(null);
                      setAnalysisError("");
                    }}
                  >
                    {supportedCrops.map((crop) => (
                      <option key={crop} value={crop}>
                        {crop}
                      </option>
                    ))}
                  </select>
                </div>

                <button
                  className="secondary-button"
                  onClick={clearSelectedImage}
                  disabled={isAnalyzing}
                >
                  Remove Image
                </button>

                <button
                  className="primary-button analyze-button"
                  onClick={analyzeCrop}
                  disabled={isAnalyzing}
                >
                  <ScanLine size={20} />

                  {isAnalyzing
                    ? "Analyzing Crop..."
                    : "Analyze Crop"}
                </button>

                {isAnalyzing && (
                  <div className="analysis-loading">
                    <p>
                      AI is examining your crop image.
                      Please wait...
                    </p>
                  </div>
                )}

                {analysisError && (
                  <p className="analysis-error">
                    {analysisError}
                  </p>
                )}

                {predictionResult && (
                  <div className="prediction-result">
                    <div className="result-header">
                      <h2>🌿 {t.diagnosisResult}</h2>

                      <p>{t.analysisComplete}</p>
                    </div>

                    <div className="main-prediction">
                      <span className="result-label">
                        {t.selectedCrop}
                      </span>

                      <h3>{selectedCrop}</h3>

                      <span className="result-label">
                        {t.detectedCondition}
                      </span>

                      <h3>
                        {formatDiseaseName(
                          predictionResult.prediction ||
                          predictionResult.class_name
                        )}
                      </h3>

                      <div className="confidence-display">
                        <span className="result-label">
                          {t.aiConfidence}
                        </span>

                        <strong>
                          {formatConfidence(
                            predictionResult.confidence
                          )}
                        </strong>
                      </div>
                    </div>

                    {Array.isArray(predictionResult.top3) &&
                      predictionResult.top3.length > 0 && (
                        <div className="top-predictions">
                          <h3>{t.topPredictions}</h3>

                          {predictionResult.top3.map(
                            (item, index) => {
                              const name =
                                item.prediction ||
                                item.class_name ||
                                item.label ||
                                item.name ||
                                "Unknown";

                              const confidence =
                                item.confidence;

                              return (
                                <div
                                  className="top-prediction-item"
                                  key={index}
                                >
                                  <div className="prediction-item-info">
                                    <span>
                                      {formatDiseaseName(name)}
                                    </span>

                                    <strong>
                                      {formatConfidence(
                                        confidence
                                      )}
                                    </strong>
                                  </div>

                                  <div className="confidence-bar">
                                    <div
                                      className="confidence-fill"
                                      style={{
                                        width: `${getConfidencePercentage(
                                          confidence
                                        )}%`,
                                      }}
                                    />
                                  </div>
                                </div>
                              );
                            }
                          )}
                        </div>
                      )}

                    {predictionResult.gradcam_image && (
                      <div className="gradcam-section">
                        <h3>{t.visualExplanation}</h3>

                        <p>
                          {t.visualExplanationDescription}
                        </p>

                        <img
                          src={predictionResult.gradcam_image}
                          alt={t.gradcamAlt}
                          className="gradcam-image"
                        />
                      </div>
                    )}

                    {isDiseaseInfoLoading && (
                      <div className="disease-info-loading">
                        <p>{t.infoLoading}</p>
                      </div>
                    )}

                    {diseaseInfoError && (
                      <div className="analysis-error">
                        {diseaseInfoError}
                      </div>
                    )}

                    {diseaseInfo && (
                      <div className="disease-info-section">
                        <h2>🌱 {t.diseaseInformation}</h2>

                        {diseaseInfo.scientific_name && (
                          <div className="disease-info-card">
                            <h3>{t.scientificName}</h3>
                            <p>{diseaseInfo.scientific_name}</p>
                          </div>
                        )}

                        {diseaseInfo.description && (
                          <div className="disease-info-card">
                            <h3>{t.aboutDisease}</h3>
                            <p>{diseaseInfo.description}</p>
                          </div>
                        )}

                        {Array.isArray(diseaseInfo.symptoms) &&
                          diseaseInfo.symptoms.length > 0 && (
                            <div className="disease-info-card">
                              <h3>{t.symptoms}</h3>
                              <ul>
                                {diseaseInfo.symptoms.map((item, index) => (
                                  <li key={index}>{item}</li>
                                ))}
                              </ul>
                            </div>
                          )}

                        {Array.isArray(diseaseInfo.possible_causes) &&
                          diseaseInfo.possible_causes.length > 0 && (
                            <div className="disease-info-card">
                              <h3>{t.possibleCauses}</h3>
                              <ul>
                                {diseaseInfo.possible_causes.map((item, index) => (
                                  <li key={index}>{item}</li>
                                ))}
                              </ul>
                            </div>
                          )}

                        {Array.isArray(diseaseInfo.management) &&
                          diseaseInfo.management.length > 0 && (
                            <div className="disease-info-card">
                              <h3>{t.fieldManagement}</h3>
                              <ul>
                                {diseaseInfo.management.map((item, index) => (
                                  <li key={index}>{item}</li>
                                ))}
                              </ul>
                            </div>
                          )}

                        {Array.isArray(diseaseInfo.prevention) &&
                          diseaseInfo.prevention.length > 0 && (
                            <div className="disease-info-card">
                              <h3>{t.prevention}</h3>
                              <ul>
                                {diseaseInfo.prevention.map((item, index) => (
                                  <li key={index}>{item}</li>
                                ))}
                              </ul>
                            </div>
                          )}

                        {Array.isArray(diseaseInfo.organic_control) &&
                          diseaseInfo.organic_control.length > 0 && (
                            <div className="disease-info-card">
                              <h3>{t.organicControl}</h3>
                              <ul>
                                {diseaseInfo.organic_control.map((item, index) => (
                                  <li key={index}>{item}</li>
                                ))}
                              </ul>
                            </div>
                          )}

                        {diseaseInfo.chemical_control && (
                          <div className="disease-info-card chemical-guidance">
                            <h3>{t.chemicalGuidance}</h3>
                            <p>{diseaseInfo.chemical_control}</p>
                          </div>
                        )}

                        {diseaseInfo.important_note && (
                          <div className="disease-important-note">
                            <strong>{t.important}</strong>
                            <p>{diseaseInfo.important_note}</p>
                          </div>
                        )}
                      </div>
                    )}

                    <div className="result-disclaimer">
                      <p>
                        <strong>{t.note}</strong>
                      </p>
                      <p>{t.disclaimer}</p>
                    </div>
                  </div>
                )}
              </>
            )}
          </div>

          <p className="diagnosis-note">
            Our AI supports Bell Pepper, Grapes, Paddy,
            Potato and Tomato.
          </p>
        </main>
      </div>
    );
  }

  return (
    <div className="website">
      <nav className="navbar">
        <div className="brand">
          <div className="brand-icon">
            <Sprout size={26} />
          </div>

          <div className="brand-text">
            <span className="brand-name">
              AgroKrishiDrishti
            </span>

            <span className="brand-subtitle">
              SMART AGRICULTURE
            </span>
          </div>
        </div>

        <div className="nav-links">
          <a href="#home">{t.home}</a>
          <a href="#technology">{t.technology}</a>
          <a href="#crops">{t.crops}</a>
          <a href="#about">{t.about}</a>
        </div>

        <div className="nav-actions">
          <div className="language-button">
            <Globe2 size={16} />
            <select
              value={selectedLanguage}
              onChange={(e) => setSelectedLanguage(e.target.value)}
              aria-label="Select language"
            >
              {languageOptions.map((lang) => (
                <option key={lang.value} value={lang.value}>
                  {lang.label}
                </option>
              ))}
            </select>
            <ChevronDown size={14} />
          </div>

          <button className="nav-login">
            {t.signIn}
          </button>

          <button
            className="nav-cta"
            onClick={() => setShowDiagnosis(true)}
          >
            {t.getStarted}
            <ArrowRight size={16} />
          </button>
        </div>

        <button className="mobile-menu">
          <Menu />
        </button>
      </nav>

      <main>
        <section className="hero" id="home">
          <div className="hero-content">
            <motion.div
              className="eyebrow"
              initial={{ opacity: 0, y: 15 }}
              animate={{ opacity: 1, y: 0 }}
            >
              <span className="eyebrow-dot" />
              {t.heroTag}
            </motion.div>

            <motion.h1
              initial={{ opacity: 0, y: 25 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.7 }}
            >
              {t.heroTitle}
              <br />
              <span>{t.heroTitle2}</span>
            </motion.h1>

            <motion.p
              className="hero-description"
              initial={{ opacity: 0, y: 15 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.2 }}
            >
              {t.heroDescription}
            </motion.p>

            <motion.div
              className="hero-buttons"
              initial={{ opacity: 0, y: 15 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.35 }}
            >
              <button
                className="primary-button"
                onClick={() => setShowDiagnosis(true)}
              >
                <ScanLine size={18} />
                {t.startDiagnosis}
                <ArrowRight size={18} />
              </button>

              <button
                className="secondary-button"
                onClick={() => {
                  document
                    .getElementById("technology")
                    ?.scrollIntoView({
                      behavior: "smooth",
                    });
                }}
              >
                {t.exploreTechnology}
              </button>
            </motion.div>

            <div className="hero-trust">
              <div className="trust-item">
                <ShieldCheck size={18} />
                <span>{t.aiInsights}</span>
              </div>

              <div className="trust-item">
                <Leaf size={18} />
                <span>{t.farmerFirst}</span>
              </div>
            </div>
          </div>

          <motion.div
            className="hero-visual"
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 1 }}
          >
            <div className="visual-glow" />

            <div className="floating-card top-card">
              <div className="card-icon green-icon">
                <ScanLine size={20} />
              </div>

              <div>
                <strong>{t.aiCropIntelligence}</strong>
                <span>{t.plantAnalysis}</span>
              </div>
            </div>

            <div className="plant-image">
              <img
                src="https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=1200&q=85"
                alt="Green agricultural fields"
              />

              <div className="image-overlay" />

              <div className="scan-frame">
                <div className="scan-corner top-left" />
                <div className="scan-corner top-right" />
                <div className="scan-corner bottom-left" />
                <div className="scan-corner bottom-right" />

                <motion.div
                  className="scan-line"
                  animate={{ y: [0, 190, 0] }}
                  transition={{
                    duration: 4,
                    repeat: Infinity,
                    ease: "easeInOut",
                  }}
                />
              </div>

              <div className="image-label">
                <span className="live-dot" />
                {t.fieldMonitoring}
              </div>
            </div>

            <div className="floating-card bottom-card">
              <div className="card-icon yellow-icon">
                <Sun size={20} />
              </div>

              <div>
                <strong>{t.smarterDecisions}</strong>
                <span>{t.healthyCrops}</span>
              </div>
            </div>

            <div className="visual-decoration decoration-one">
              <Sprout size={28} />
            </div>

            <div className="visual-decoration decoration-two">
              <Leaf size={25} />
            </div>
          </motion.div>
        </section>

        <section className="feature-strip" id="technology">
          <div className="feature">
            <div className="feature-icon">
              <ScanLine />
            </div>

            <div>
              <h3>{t.aiDiagnosis}</h3>
              <p>
                {t.diagnosisDescription}
              </p>
            </div>
          </div>

          <div className="feature">
            <div className="feature-icon">
              <Leaf />
            </div>

            <div>
              <h3>{t.cropProtection}</h3>
              <p>
                {t.protectionDescription}
              </p>
            </div>
          </div>

          <div className="feature">
            <div className="feature-icon">
              <Globe2 />
            </div>

            <div>
              <h3>{t.farmerFriendly}</h3>
              <p>
                {t.farmerFriendlyDescription}
              </p>
            </div>
          </div>
        </section>

        <section className="bottom-section" id="crops">
          <div>
            <span className="section-tag">
              {t.sectionTag}
            </span>

            <h2>
              {t.bottomTitle}
            </h2>
          </div>

          <p>
            {t.bottomDescription}
          </p>
        </section>
      </main>

      <footer id="about">
        <div className="footer-brand">
          <Sprout size={20} />
          AgroKrishiDrishti
        </div>

        <p>{t.footerText}</p>
      </footer>
    </div>
  );
}

export default App;
