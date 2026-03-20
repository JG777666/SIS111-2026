import readline from "node:readline/promises";
import { stdin as input, stdout as output } from "node:process";

const rl = readline.createInterface({ input, output });

function calculadora(num1: number, num2: number, operador: string) {
    if (operador == "+") return num1 + num2;
    if (operador == "-") return num1 - num2;
    if (operador == "*") return num1 * num2;
    if (operador == "/") return num1 / num2;
    else return "Operador no válido";
}

const num1 = Number(await rl.question("Primer numero: "));
const operador = await rl.question("Operacion (+ - * /): ");
const num2 = Number(await rl.question("Segundo numero: "));

console.log(`El resultado es: ${calculadora(num1, num2, operador)}`);

rl.close();