import { createServer } from 'node:http';
import { handleRequest } from './controller.js';

createServer(handleRequest).listen(3101, '127.0.0.1');
