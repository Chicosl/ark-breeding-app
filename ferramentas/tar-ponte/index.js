// O @capacitor/cli 6 faz `require("tar").default.extract(...)`. O tar 8 (sem as falhas de segurança
// do tar 6 e 7) não tem export default; esta ponte acrescenta.
const tar = require("tar-corrigido");
module.exports = Object.assign({}, tar, { default: tar, __esModule: true });
