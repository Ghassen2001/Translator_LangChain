import { BrowserRouter, Routes, Route } from "react-router-dom";
import Home from "./Home";
import Translate from "./Translate";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/translate" element={<Translate />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
