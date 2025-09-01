const express = require('express');
const app = express();
const PORT = process.env.PORT || 3000;


app.use(express.json());


const indexRoutes = require('./routes/index');
app.use('/', indexRoutes);


app.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});