import readline from "node:readline/promises";
import { stdin as input, stdout as output } from "node:process";

const rl = readline.createInterface({ input, output });

const x =await rl.question("ingresa un numero: ")
const z = (15+(2*x/3))/(x**2+2)
console.log(`el valor de z es : ${z}`)
rl.close()
