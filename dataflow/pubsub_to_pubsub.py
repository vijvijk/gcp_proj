import argparse
import logging
import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions, StandardOptions
from dotenv import load_dotenv 
import os
load_dotenv()


SUBSCRIPTION_ID = os.environ["SUBSCRIPTION_NAME"]
PROJECT_ID = os.environ["GCP_PROJECT_ID"]

class UppercaseTransform(beam.DoFn):
    """A sample transformation that decodes raw bytes, 
    modifies the string, and encodes it back to bytes."""
    def process(self, element):
        try:
            # Pub/Sub payloads are received as raw bytes
            text_data = element.decode('utf-8')
            
            # --- DO YOUR PROCESSING HERE ---
            modified_text = text_data.upper()
            # -------------------------------
            
            # Pub/Sub output must be encoded back to bytes
            yield modified_text.encode('utf-8')
        except Exception as e:
            logging.error(f"Error processing element: {e}")

def run():
    # 1. Define command-line arguments for flexibility
    parser = argparse.ArgumentParser()
    parser.add_argument('--input_topic', required=True, help='projects/<ID>/topics/<NAME>')
    parser.add_argument('--output_topic', required=True, help='projects/<ID>/topics/<NAME>')
    
    # Parse known args, leaving the rest for Beam's PipelineOptions
    known_args, pipeline_args = parser.parse_known_args()

    # 2. Configure Pipeline Options
    options = PipelineOptions(pipeline_args)
    
    # CRITICAL: Dataflow needs to know this is an endless streaming job
    options.view_as(StandardOptions).streaming = True

    # 3. Build the Pipeline Graph
    with beam.Pipeline(options=options) as p:
        (
            p 
            | "Read From PubSub" >> beam.io.ReadFromPubSub(topic=known_args.input_topic)
            | "Transform Text"   >> beam.ParDo(UppercaseTransform())
            | "Write To PubSub"  >> beam.io.WriteToPubSub(topic=known_args.output_topic)
        )

if __name__ == '__main__':
    logging.getLogger().setLevel(logging.INFO)
    run()