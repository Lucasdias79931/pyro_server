
import Pyro5.api
import Pyro5.nameserver
import os
import asyncio

from io import StringIO

import sys
from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
import re

# Função para verificar se uma sequência possui mais de 30 N's consecutivos

DATABASE = 'All_sequences/'

os.makedirs(DATABASE,exist_ok=True)



class FILTER_BY_NS:
    def __init__(self):
        pass

    @staticmethod
    def possui_mais_de_40_ns(sequencia):
        # Define a regex para encontrar mais de 40 'N', 'n' ou '-' seguidos
        padrao = re.compile(r'[Nn-]{41,}')
        # Verifica se o padrão existe na sequência
        return bool(padrao.search(sequencia))

    @staticmethod
    def read_gene_sequences(file_genome_sequences):
        multiple_genomes = []
        with open(file_genome_sequences) as handle:
            for values in SeqIO.FastaIO.SimpleFastaParser(handle):
                sequence_id, sequence = values
                multiple_genomes.append((sequence_id, sequence))
        return multiple_genomes
    




class Processing:
    def __init__(self):
        pass
    @staticmethod
    def save_chunk(chunkFasta:bytes, name_path):
        try:
            fullpath = os.path.join(DATABASE, name_path)
            with open(fullpath, 'wb') as file:
                file.write(chunkFasta)
            return fullpath
        except Exception as e:
            raise e

    @staticmethod
    def filter_fasta_bytes(path_fasta: str) -> bytes:
        sequencias = FILTER_BY_NS.read_gene_sequences(path_fasta)
        filtradas = []
        for seq_id, seq in sequencias:
            if not FILTER_BY_NS.possui_mais_de_40_ns(seq):
                filtradas.append(SeqRecord(Seq(seq), id=seq_id, description=''))
        out_io = StringIO()
        SeqIO.write(filtradas, out_io, 'fasta')
        return out_io.getvalue().encode('utf-8')

@Pyro5.api.expose
class ServerProcessing:
    def treat_sequence(chunkFasta: bytes, name_path: str) -> bytes:
        
        path = Processing.save_chunk(chunkFasta, name_path)
        
        return Processing.filter_fasta_bytes(path)