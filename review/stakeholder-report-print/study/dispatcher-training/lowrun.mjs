// lowrun.mjs <script> [args]: runs a script of this folder at the lowest process priority (19) of this process
import os from 'os';import {pathToFileURL} from 'url';import path from 'path';os.setPriority(19);const f=process.argv[2];process.argv.splice(1,2,f);await import(pathToFileURL(path.resolve(f)));
