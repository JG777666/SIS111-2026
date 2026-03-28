import readline from "node:readline/promises";
import { stdin as input, stdout as output } from "node:process";

const rl = readline.createInterface({ input, output });

function aleatorio(n: number){
    let count=0
    let pares=""
    let impares=""
    while(count<n){
        let numero= Math.floor(Math.random()*100)+1;
        console.log(numero)
        if(numero%2==0) pares+= `${numero},`;
        else impares +=`${numero},`;
    }
    return `Pares: ${pares}\nImpares: ${impares}`
}
console.log(aleatorio(n,));
rl.close()