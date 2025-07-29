const express = require("express");
const cors = require("cors");
const dotenv = require("dotenv");
const analyzeText = require("./perspective");

dotenv.config();
const app = express();
app.use(cors());
app.use(express.json());

app.post("/analyze", async (req, res) => {
  const result = await analyzeText(req.body.text);
  res.json(result);
});

app.listen(3000, () => console.log("API running on port 3000"));
