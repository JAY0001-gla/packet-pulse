import {JourneyLab} from '../src/journey.mjs';
import assert from 'node:assert/strict';
const l=new JourneyLab();const start=performance.now();l.arBlank();
for(let i=0;i<3;i++)l.arAddDevice('S'+i,'switch',0,100+i*300,200);
for(let i=0;i<45;i++){const id='H'+i;l.arAddDevice(id,'host',10,20+(i%15)*59,30+Math.floor(i/15)*180);l.arAddCable('C'+i,id,'S'+Math.floor(i/15),10);}
l.arAddCable('T0','S0','S1',10,'trunk');l.arAddCable('T1','S1','S2',10,'trunk');l.runAll(100000);
const setup=performance.now()-start;const begin=performance.now();let success=0;
for(let i=0;i<100;i++){let r=l.ping('H'+(i%15),'H'+(30+i%15));l.runAll(100000);if(l.probes[r]?.status==='reply')success++;}
const elapsed=performance.now()-begin;assert.equal(success,100);assert.equal(Object.keys(l.nodes).length,48);assert.equal(l.pending.length,0);
console.log(JSON.stringify({devices:Object.keys(l.nodes).length,links:Object.keys(l.links).length,probes:100,replies:success,setupMs:Math.round(setup),processingMs:Math.round(elapsed),framesRetained:l.frames.length,eventsRetained:l.events.length,captureRetained:l.capture.records.length,heapUsedMiB:+(process.memoryUsage().heapUsed/1048576).toFixed(2)},null,2));
