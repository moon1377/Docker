const greetings = [
  "Hola!",
  "Buenos días",
  "Hi",
  "Que tal?",
  "Holaa",
  "Bienvenido"
];

module.exports = async (req, res) => {
    const idx = Math.floor(Math.random() * greetings.length);
    res.send({
        greeting: greetings[idx]
    });
};
