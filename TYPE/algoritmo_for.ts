import readline from "node:readline/promises";
import { stdin as input, stdout as output } from "node:process";

const rl = readline.createInterface({ input, output });

let n =1
const limite = await rl.question("ingresa un numero")
let pares=""
let impares=""
for(;n<=limite;n++)
{
    if (n%2==0) pares = `${pares} ${n},`
    else  impares = `${impares} ${n}`
}

console.log(`lista pares: ${pares}`)
console.log(`lista pares: ${impares}`)
rl.close()